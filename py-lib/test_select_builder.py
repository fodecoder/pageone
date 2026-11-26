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


def test_where_nosqlinjection_uses_placeholders():
    with pytest.raises(ValueError):
        Select("books").where("x' OR'1'='1", "<", 20).build()


def test_multiple_where_uses_placeholders():
    sql, params = (
        Select("books").where("price", "<", 20).where("price", ">=", 12).build()
    )
    assert sql == "SELECT * FROM books WHERE price < %s and price >= %s"
    assert params == (
        20,
        12,
    )


def test_like_uses_placeholders():
    sql, params = Select("books").where("price", "LIKE", "%ook%").build()
    assert sql == "SELECT * FROM books WHERE price LIKE %s"
    assert params == ("%ook%",)


def test_order_by():
    sql, params = Select("books").order_by("title", "price").build()
    assert sql == "SELECT * FROM books ORDER BY title, price"
    assert params == ()


def test_limit_uses_limit():
    sql, params = Select("books").limit(2).build()
    assert sql == "SELECT * FROM books LIMIT 2"
    assert params == ()


def test_neglects_negative_limit_uses_limit():
    sql, params = Select("books").limit(-2).build()
    assert sql == "SELECT * FROM books"
    assert params == ()


def test_builder_is_immutable():
    base = Select("books")
    cheap = base.where("price", "<", 10)
    assert base.build()[0] == "SELECT * FROM books"  # base untouched
    assert cheap is not base


def test_rejects_injection_in_identifier():
    with pytest.raises(ValueError):
        Select("books; DROP TABLE books")
