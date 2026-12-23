-- db/002_seed.sql (sketch): enough rows for the planner to have a real choice
INSERT INTO oltp.customers (email, full_name)
SELECT 'user' || g || '@example.com', 'User ' || g
FROM generate_series(1, 20000) AS g;

INSERT INTO oltp.orders (customer_id, status, created_at)
SELECT 1 + floor(random() * 20000)::int,
       (ARRAY['pending','paid','shipped','cancelled'])[1 + floor(random() * 4)::int],
       now() - random() * interval '730 days'
FROM generate_series(1, 200000);

-- authors, books, order_items (unit_price copied from books.price)
INSERT INTO oltp.authors (full_name)
SELECT g
FROM generate_series(1, 2000) AS g;

INSERT INTO oltp.books (author_id, title, category, price, stock_qty, published_on)
SELECT 1 + floor(random() * 2000)::int,
    'book ' || g || 'title',
    (ARRAY['comic','novel','horror','romance', 'action', 'love', 'fantasy'])[1 + floor(random() * 7)::int],
    random() * 2000::numeric(10, 2),
    random(0, 100)::int,
    now() - random() * interval '2500 days'
FROM generate_series(1, 5000) AS g;

INSERT INTO oltp.order_items (order_id, book_id, quantity, unit_price)
SELECT g % 200000::int,
    g % 5000::int,
    random(1, 10)::int,
    b.price
FROM generate_series(1, 200000 * 4) AS g
JOIN oltp.books as b ON b.id = (g % 5000);