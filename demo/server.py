import json
import sqlite3
from contextlib import closing
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse, parse_qs
from html import escape

DB = Path(os.environ.get('DEMO_DB', 'demo/catalog.sqlite')).resolve()
PRODUCTS = [(1, 'Hammer', 1299), (2, 'Saw', 2499), (3, 'Pliers', 899)]

def initialize():
    DB.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(DB)) as conn, conn:
        conn.execute('CREATE TABLE IF NOT EXISTS products (id INTEGER PRIMARY KEY, name TEXT NOT NULL, price INTEGER CHECK(price > 0))')
        conn.executemany('INSERT OR REPLACE INTO products VALUES (?, ?, ?)', PRODUCTS)

def products():
    with closing(sqlite3.connect(DB)) as conn, conn:
        return [dict(zip(('id', 'name', 'price'), row)) for row in conn.execute('SELECT id,name,price FROM products ORDER BY id')]

class Handler(BaseHTTPRequestHandler):
    def send(self, status, body, content_type='application/json'):
        data = body.encode() if isinstance(body, str) else json.dumps(body).encode()
        self.send_response(status)
        self.send_header('Content-Type', content_type)
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        url = urlparse(self.path)
        if url.path == '/health':
            return self.send(200, {'status': 'ok'})
        if url.path == '/api/products':
            q = parse_qs(url.query).get('q', [''])[0].lower()
            return self.send(200, [p for p in products() if q in p['name'].lower()])
        if url.path.startswith('/api/products/'):
            item = next((p for p in products() if str(p['id']) == url.path.rsplit('/', 1)[-1]), None)
            return self.send(200 if item else 404, item or {'error': 'not found'})
        if url.path != '/':
            return self.send(404, {'error': 'not found'})
        cards = ''.join(f'<li data-testid="product"><span>{escape(p["name"])}</span> <button data-testid="add-{p["id"]}" onclick="add()">Add to cart</button></li>' for p in products())
        return self.send(200, f'''<!doctype html><html lang="en"><meta charset="utf-8"><title>QA Catalog</title><main><h1>QA Catalog</h1><label for="search">Search products</label><input id="search" data-testid="search" oninput="filter()"><p>Cart: <output data-testid="cart" aria-live="polite">0</output></p><ul>{cards}</ul></main><script>let count=0;function add(){{document.querySelector('[data-testid=cart]').textContent=++count}}function filter(){{let q=document.querySelector('#search').value.toLowerCase();document.querySelectorAll('[data-testid=product]').forEach(x=>x.hidden=!x.querySelector('span').textContent.toLowerCase().includes(q))}}</script></html>''', 'text/html; charset=utf-8')

if __name__ == '__main__':
    initialize()
    ThreadingHTTPServer(('127.0.0.1', int(os.environ.get('PORT', '8765'))), Handler).serve_forever()

