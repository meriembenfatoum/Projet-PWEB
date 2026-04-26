from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector
import os

app = Flask(__name__)
CORS(app)

DB_CONFIG = {
    'host': os.environ.get('DB_HOST', 'localhost'),
    'user': os.environ.get('DB_USER', 'root'),
    'password': os.environ.get('DB_PASSWORD', ''),
    'database': os.environ.get('DB_NAME', 'shoes_catalog'),
}

def get_db():
    return mysql.connector.connect(**DB_CONFIG)


@app.route('/api/products', methods=['GET'])
def get_products():
    try:
        conn = get_db()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM products ORDER BY id DESC")
        products = cursor.fetchall()
        cursor.close()
        conn.close()
        return jsonify(products)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/products', methods=['POST'])
def add_product():
    data = request.get_json()

    name = (data.get('name') or '').strip()
    description = (data.get('description') or '').strip()
    price = data.get('price')
    image_url = (data.get('image_url') or '').strip()

    errors = {}
    if not name:
        errors['name'] = 'Product name is required.'
    if not description:
        errors['description'] = 'Description is required.'
    if price is None or price == '':
        errors['price'] = 'Price is required.'
    else:
        try:
            price = float(price)
            if price < 0:
                errors['price'] = 'Price must be a positive number.'
        except (ValueError, TypeError):
            errors['price'] = 'Price must be a valid number.'
    if not image_url:
        errors['image_url'] = 'Image URL is required.'

    if errors:
        return jsonify({'errors': errors}), 422

    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO products (name, description, price, image_url) VALUES (%s, %s, %s, %s)",
            (name, description, price, image_url)
        )
        conn.commit()
        new_id = cursor.lastrowid
        cursor.close()
        conn.close()
        return jsonify({'id': new_id, 'message': 'Product added successfully.'}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/products/search', methods=['GET'])
def search_products():
    q = request.args.get('q', '').strip()
    try:
        conn = get_db()
        cursor = conn.cursor(dictionary=True)
        if q:
            # Products whose names start with q come first, then the rest
            cursor.execute("""
                SELECT *, (name LIKE %s) AS starts_with
                FROM products
                WHERE name LIKE %s
                ORDER BY starts_with DESC, name ASC
            """, (q + '%', '%' + q + '%'))
        else:
            cursor.execute("SELECT * FROM products ORDER BY id DESC")
        products = cursor.fetchall()
        # Remove helper column
        for p in products:
            p.pop('starts_with', None)
        cursor.close()
        conn.close()
        return jsonify(products)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True, port=5000)
