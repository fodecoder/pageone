# py-lib/select_builder.py
from __future__ import annotations

import re
from dataclasses import dataclass, replace

_IDENT = re.compile(r"[a-z_][a-z0-9_]*")
_OPS = {"=", "<>", "<", "<=", ">", ">=", "LIKE", "ILIKE"}


def _check_ident(name: str) -> str:
    if not _IDENT.fullmatch(name):
        raise ValueError(f"invalid identifier: {name!r}")
    return name


@dataclass(frozen=True)
class Select:
    table: str
    _columns: tuple[str, ...] = ()
    _wheres: tuple[tuple[str, str, object], ...] = ()
    _order: tuple[str, ...] = ()
    _limit: int | None = None

    def __post_init__(self) -> None:
        _check_ident(self.table)

    def columns(self, *names: str) -> Select:
        # validate every name, return a NEW Select via dataclasses.replace
        new_columns = list(self._columns)
        for name in names:
            if _check_ident(name):
                new_columns.append(name)

        return replace(self, _columns=new_columns)

    def where(self, column: str, op: str, value: object) -> Select:
        # validate column and op (must be in _OPS); append to _wheres
        new_op = list(self._wheres)
        # for where in self._wheres:
        #     new_op.append(where)
        if _check_ident(column) and op in _OPS:
            new_op.append((column, op, value))
        return replace(self, _wheres=new_op)

    def order_by(self, *order_by_column_names: str) -> Select:
        # validate every name
        new_order_by_column_names = list(self._order)
        for name in order_by_column_names:
            if _check_ident(name):
                new_order_by_column_names.append(name)
        return replace(self, _order=new_order_by_column_names)

    def limit(self, row_limit: int) -> Select:
        # validate limit is not negative
        if row_limit < 0:
            return self
        return replace(self, _limit=row_limit)

    def build(self) -> tuple[str, tuple]:
        # return (sql, params). Use %s placeholders. "SELECT *" if no columns.
        # Values must NEVER be formatted into the SQL string.
        sql = "SELECT "
        params = []

        # SELECT
        if self._columns:
            sql += ", ".join(self._columns)
        else:
            sql += "*"

        sql += " "

        # FROM
        if self.table:
            sql += "FROM " + self.table

        # WHERE
        if self._wheres:
            sql += " WHERE "
            sql += " and ".join(
                where_clause[0] + " " + where_clause[1] + " %s"
                for where_clause in self._wheres
            )
            params = tuple(where_clause[2] for where_clause in self._wheres)

        # ORDER BY
        if self._order:
            sql += " ORDER BY "
            sql += ", ".join(order for order in self._order)

        # LIMIT
        if self._limit:
            sql += " LIMIT " + str(self._limit)

        return (sql, tuple(params))
