-- db/001_schema.sql
CREATE SCHEMA IF NOT EXISTS oltp;

CREATE TABLE oltp.authors (
    id        bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    full_name text NOT NULL CHECK (length(trim(full_name)) > 0)
);

CREATE TABLE oltp.books (
    id           bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    author_id    bigint NOT NULL REFERENCES oltp.authors (id),
    title        text NOT NULL,
    category     text NOT NULL,
    price        numeric(10,2) NOT NULL CHECK (price >= 0),
    stock_qty    integer NOT NULL DEFAULT 0 CHECK (stock_qty >= 0),
    published_on date
);

-- customers: id, email UNIQUE NOT NULL, full_name, created_at timestamptz DEFAULT now()
CREATE TABLE oltp.customers (
    id           bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    email        text UNIQUE NOT NULL,
    full_name    text,
    created_at    timestamptz DEFAULT now()
);

-- orders: id, customer_id FK, status CHECK IN ('pending','paid','shipped','cancelled'), created_at
CREATE TABLE oltp.orders (
    id           bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    customer_id  bigint NOT NULL REFERENCES oltp.customers (id),
    status       text CHECK (status IN ('pending','paid','shipped','cancelled')), 
    created_at   timestamptz DEFAULT now()
);

-- order_items: PRIMARY KEY (order_id, line_no), book_id FK, quantity > 0, unit_price numeric(10,2)
CREATE TABLE oltp.order_items (
    order_id     bigint NOT NULL,
    line_no      bigint GENERATED ALWAYS,
    book_id      bigint NOT NULL REFERENCES oltp.books (id),
    quantity     int CHECK (quantity> 0), 
    unit_price   numeric(10,2),
    PRIMARY KEY (order_id, line_no)
);

-- indexes on the foreign key columns you will actually query by
CREATE INDEX IF NOT EXISTS author_id_books
ON oltp.books(author_id);

CREATE INDEX IF NOT EXISTS customer_id_customers
ON oltp.customers(id);