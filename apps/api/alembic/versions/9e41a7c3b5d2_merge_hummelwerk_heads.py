"""merge: share link defaults and custom video thumbnail

Revision ID: 9e41a7c3b5d2
Revises: 5d3304e7ce8d, 7c2e9b14d0a3
Create Date: 2026-12-10

Only in the hummelwerk branch, which carries both changes before upstream
has merged either: each adds one nullable column and both revise
d4a8e1c6b372, so this joins the two heads without doing anything.
"""
from typing import Sequence, Union

revision: str = '9e41a7c3b5d2'
down_revision: Union[str, Sequence[str], None] = ('5d3304e7ce8d', '7c2e9b14d0a3')
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
