// web-static/app.js
const listEl = document.querySelector('#book-list');
const statusEl = document.querySelector('#status');
const searchEl = document.querySelector('#search');

let books = [];
let filteredBooks = [];

async function loadBooks() {
    statusEl.textContent = 'Loading...';
    try {
        const response = await fetch('books.json');

        if (!response.ok) throw new Error(`HTTP ${response.status}`);

        books = await response.json();
        statusEl.textContent = '';

        render(books);
    } catch (err) {
        statusEl.textContent = 'Could not load the catalog.';
        console.error(err);
    }
}

function render(items) {
    listEl.replaceChildren(); // clear previous cards

    for (const book of items) {
        const li = document.createElement('li');

        const article = document.createElement('article');
        li.appendChild(article);

        const title = document.createElement('h2');
        title.textContent = book.title;
        article.appendChild(title);

        const author = document.createElement('author');
        author.textContent = book.author;
        article.appendChild(author);

        const price = document.createElement('price');
        author.textContent = book.price;
        article.appendChild(price);

        listEl.append(li);
    }
}

searchEl.addEventListener('input', () => {
    // TODO: filter `books` by title (case-insensitive), then call render().
    filteredBooks = books.filter(b => b.title.toLowerCase().includes(searchEl.value.toLowerCase()));
    render(filteredBooks);
});

loadBooks();