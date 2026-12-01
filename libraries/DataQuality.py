import sqlite3
from pathlib import Path
from robot.api.deco import keyword, library

@library(scope='SUITE', auto_keywords=False)
class DataQuality:
    @keyword
    def read_catalog(self, path):
        uri = Path(path).resolve().as_uri() + '?mode=ro'
        with sqlite3.connect(uri, uri=True) as conn:
            return [dict(zip(('id', 'name', 'price'), row)) for row in conn.execute('SELECT id,name,price FROM products ORDER BY id')]

    @keyword
    def validate_product_contract(self, products):
        assert isinstance(products, list) and products, 'Expected non-empty product list'
        ids = set()
        for product in products:
            assert type(product['id']) is int and product['id'] > 0
            assert isinstance(product['name'], str) and product['name'].strip()
            assert type(product['price']) is int and product['price'] > 0
            assert product['id'] not in ids, 'Duplicate product ID'
            ids.add(product['id'])
