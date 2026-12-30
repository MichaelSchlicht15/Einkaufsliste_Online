"""Integrationstest mit echtem Projektmodell; eigenes Flask-Objekt, keine Config/app."""
import tempfile
from pathlib import Path
import unittest
from unittest.mock import patch
from flask import Flask
from sqlalchemy import select
from extensions import db
from models import Benutzer, Haushalt, HaushaltMitglied, Kategorie
from services.haushalt_service import haushalt_einrichten
from services.standardkategorien import STANDARDKATEGORIEN


class HouseholdTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.app = Flask(__name__, instance_path=self.tmp.name)
        self.app.config.update(TESTING=True, SQLALCHEMY_DATABASE_URI='sqlite:///' + (Path(self.tmp.name)/'synthetic.db').as_posix(), SQLALCHEMY_TRACK_MODIFICATIONS=False)
        db.init_app(self.app)
        self.ctx = self.app.app_context()
        self.ctx.push()
        self.addCleanup(self.cleanup_db)
        db.create_all()

    def cleanup_db(self):
        db.session.remove()
        db.engine.dispose()
        self.ctx.pop()
        self.tmp.cleanup()

    def user(self, label):
        u = Benutzer(vorname='Test', nachname=label, email=label+'@example.invalid', passwort_hash='synthetic', aktiv=True)
        db.session.add(u)
        db.session.flush()
        uid = u.id
        db.session.commit()
        db.session.remove()
        return uid

    def categories(self, hid):
        names = db.session.execute(select(Kategorie.name).where(Kategorie.haushalt_id==hid).order_by(Kategorie.sortierung)).scalars().all()
        db.session.remove()
        return names

    def test_two_households_and_repeat(self):
        a, b = self.user('a'), self.user('b')
        ha, hb = haushalt_einrichten(a), haushalt_einrichten(b)
        self.assertTrue(ha.neu_erstellt and hb.neu_erstellt)
        self.assertNotEqual(ha.zugriff.haushalt_id, hb.zugriff.haushalt_id)
        for h in (ha, hb):
            self.assertEqual(self.categories(h.zugriff.haushalt_id), list(STANDARDKATEGORIEN))
        self.assertFalse(haushalt_einrichten(a).neu_erstellt)
        self.assertEqual(self.categories(ha.zugriff.haushalt_id), list(STANDARDKATEGORIEN))
        k = db.session.execute(select(Kategorie).where(Kategorie.haushalt_id==ha.zugriff.haushalt_id, Kategorie.name=='Obst')).scalar_one()
        k.name = 'Eigenes Obst'
        db.session.commit()
        db.session.remove()
        self.assertFalse(haushalt_einrichten(a).neu_erstellt)
        self.assertIn('Eigenes Obst', self.categories(ha.zugriff.haushalt_id))
        self.assertNotIn('Obst', self.categories(ha.zugriff.haushalt_id))
        self.assertIn('Obst', self.categories(hb.zugriff.haushalt_id))

    def test_atomic_rollback(self):
        uid = self.user('rollback')
        def fail(execute, hid):
            execute('INSERT INTO kategorien (haushalt_id,name,sortierung,aktiv) VALUES (?,?,?,?)',(hid,'Test',1,1))
            raise RuntimeError('synthetic rollback')
        with patch('services.haushalt_service.standardkategorien_ergaenzen', fail):
            with self.assertRaises(RuntimeError):
                haushalt_einrichten(uid)
        for model in (Haushalt, HaushaltMitglied, Kategorie):
            self.assertEqual(db.session.execute(select(model)).scalars().all(), [])
        db.session.remove()


if __name__ == '__main__':
    unittest.main()
