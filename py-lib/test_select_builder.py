import pytest
from select_builder import Select


def test_basic_select():
    sql, params = Select("books").columns("id", "title").build()
    assert sql == "SELECT id, title FROM books"
    assert params == ()


def test_where_uses_placeholders():
    sql, params = Select("books").where("price", "<", 20).build()
    assert sql == "SELECT * FROM books WHERE price < %s"
    assert params == (20,)


def test_builder_is_immutable():
    base = Select("books")
    cheap = base.where("price", "<", 10)
    assert base.build()[0] == "SELECT * FROM books"  # base untouched
    assert cheap is not base


def test_rejects_injection_in_identifier():
    with pytest.raises(ValueError):
        Select("books; DROP TABLE books")
