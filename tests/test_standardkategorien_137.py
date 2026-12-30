import os
from contextlib import closing
from pathlib import Path
import sqlite3
import tempfile
import unittest
from services.standardkategorien import STANDARDKATEGORIEN, namensschluessel, standardkategorien_ergaenzen
from standardkategorien_import import run


class SQLiteTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / 'test.db'
        self.back = Path(self.tmp.name) / 'back'
        self.back.mkdir(mode=0o700)
        db = sqlite3.connect(self.path)
        try:
            db.executescript('''
                PRAGMA foreign_keys=ON;
                CREATE TABLE haushalte(id INTEGER PRIMARY KEY, aktiv INTEGER NOT NULL);
                CREATE TABLE kategorien(id INTEGER PRIMARY KEY,haushalt_id INTEGER NOT NULL REFERENCES haushalte(id),name TEXT NOT NULL,beschreibung TEXT,symbol TEXT,sortierung INTEGER NOT NULL,aktiv INTEGER NOT NULL,UNIQUE(haushalt_id,name));
                CREATE TABLE artikel(id INTEGER PRIMARY KEY,kategorie_id INTEGER REFERENCES kategorien(id),name TEXT);
                INSERT INTO haushalte VALUES(1,1),(2,1),(3,0);
                INSERT INTO kategorien VALUES(11,1,'  obst  ','Individuell','X',94,0),(12,1,'Meine Kategorie',NULL,NULL,7,1),(13,3,'Obst',NULL,NULL,1,1);
                INSERT INTO artikel VALUES(1,11,'Testartikel');
            ''')
            db.commit()
        finally:
            db.close()

    def rows(self, sql):
        db = sqlite3.connect(self.path)
        try:
            return db.execute(sql).fetchall()
        finally:
            db.close()

    def test_liste(self):
        self.assertEqual(len(STANDARDKATEGORIEN), 50)
        self.assertEqual(len(set(map(namensschluessel, STANDARDKATEGORIEN))), 50)
        self.assertEqual(STANDARDKATEGORIEN[0], 'Obst')
        self.assertEqual(STANDARDKATEGORIEN[-1], 'Sonstiges')
        self.assertTrue(all(len(n) <= 100 for n in STANDARDKATEGORIEN))

    def test_plan_and_import(self):
        before = self.rows('SELECT * FROM kategorien ORDER BY id')
        self.assertEqual(run(self.path), 99)
        self.assertEqual(self.rows('SELECT * FROM kategorien ORDER BY id'), before)
        self.assertEqual(run(self.path, True, self.back), 99)
        self.assertEqual(self.rows('SELECT count(*) FROM kategorien GROUP BY haushalt_id ORDER BY haushalt_id'), [(51,), (50,), (1,)])
        self.assertEqual(self.rows('SELECT * FROM kategorien WHERE id IN (11,12,13) ORDER BY id'), before)
        self.assertEqual(self.rows('SELECT * FROM artikel'), [(1,11,'Testartikel')])
        self.assertEqual(self.rows('SELECT name FROM kategorien WHERE haushalt_id=2 ORDER BY sortierung'), [(x,) for x in STANDARDKATEGORIEN])
        self.assertEqual(self.rows('SELECT sortierung FROM kategorien WHERE haushalt_id=1 AND name="Gemüse"'), [(95,)])
        self.assertEqual(run(self.path, True, self.back), 0)
        backups = list(self.back.glob('*.db'))
        self.assertEqual(len(backups), 1)
        with closing(sqlite3.connect(backups[0])) as backup:
            self.assertEqual(backup.execute('SELECT * FROM kategorien ORDER BY id').fetchall(), before)

    def test_rollback(self):
        db = sqlite3.connect(self.path)
        try:
            db.execute('BEGIN IMMEDIATE')
            self.assertEqual(standardkategorien_ergaenzen(db.execute, 2), 50)
            db.rollback()
            self.assertEqual(self.rows('SELECT count(*) FROM kategorien WHERE haushalt_id=2'), [(0,)])
            for invalid in [True, -1, 999, 3]:
                with self.assertRaises(ValueError):
                    standardkategorien_ergaenzen(db.execute, invalid)
        finally:
            db.close()

    def test_bad_schema(self):
        db = sqlite3.connect(self.path)
        db.execute('ALTER TABLE kategorien ADD COLUMN unerwartet TEXT')
        db.commit()
        db.close()
        with self.assertRaises(RuntimeError):
            run(self.path, True, self.back)
        self.assertEqual(list(self.back.iterdir()), [])


if __name__ == '__main__':
    unittest.main()
