"""Manuelle Kaufmengen je Filiale, ohne Änderung bestehender Käufe."""
from alembic import op
import sqlalchemy as sa

revision = '66a7be900001'
down_revision = 'f7c4eff41ea3'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table('einkaufsorte',
        sa.Column('position_id', sa.Integer, sa.ForeignKey('einkaufspositionen.id'), primary_key=True),
        sa.Column('geschaeft_id', sa.Integer, sa.ForeignKey('geschaefte.id'), primary_key=True),
        sa.Column('menge', sa.Numeric(12, 3), nullable=False),
        sa.CheckConstraint('menge > 0 AND menge <= 999999999.999', name='ck_einkaufsort_menge'))
    op.create_index('ix_einkaufsorte_geschaeft_id', 'einkaufsorte', ['geschaeft_id'])


def downgrade():
    if op.get_bind().execute(sa.text('SELECT 1 FROM einkaufsorte LIMIT 1')).first():
        raise RuntimeError('Abbruch: Einkaufsorte enthalten Kaufdaten.')
    op.drop_table('einkaufsorte')
