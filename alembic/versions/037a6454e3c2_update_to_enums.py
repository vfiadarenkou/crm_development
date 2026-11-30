"""update to enums

Revision ID: 037a6454e3c2
Revises: a695e0d193c2
Create Date: 2026-11-30 20:17:09.385826

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql


# revision identifiers, used by Alembic.
revision: str = '037a6454e3c2'
down_revision: Union[str, Sequence[str], None] = 'a695e0d193c2'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:

    dealstage_enum = postgresql.ENUM('DRAFT', 'NEGOTIATIONS', 'SIGNED', 'CLOSED', name='dealstage')
    dealstage_enum.create(op.get_bind(), checkfirst=True)

    userrole_enum = postgresql.ENUM('ADMIN', 'MANAGER', 'USER', name='userrole')
    userrole_enum.create(op.get_bind(), checkfirst=True)


    op.alter_column(
        'deals', 'stage',
        existing_type=sa.VARCHAR(),
        type_=dealstage_enum,
        existing_nullable=False,
        postgresql_using='stage::dealstage'
    )
    op.alter_column(
        'users', 'role',
        existing_type=sa.VARCHAR(),
        type_=userrole_enum,
        existing_nullable=False,
        postgresql_using='role::userrole'
    )

def downgrade() -> None:
    op.alter_column(
        'users', 'role',
        existing_type=postgresql.ENUM('ADMIN', 'MANAGER', 'USER', name='userrole'),
        type_=sa.VARCHAR(),
        existing_nullable=False,
        postgresql_using='role::varchar'
    )
    op.alter_column(
        'deals', 'stage',
        existing_type=postgresql.ENUM('DRAFT', 'NEGOTIATIONS', 'SIGNED', 'CLOSED', name='dealstage'),
        type_=sa.VARCHAR(),
        existing_nullable=False,
        postgresql_using='stage::varchar'
    )


    postgresql.ENUM(name='userrole').drop(op.get_bind(), checkfirst=True)
    postgresql.ENUM(name='dealstage').drop(op.get_bind(), checkfirst=True)
