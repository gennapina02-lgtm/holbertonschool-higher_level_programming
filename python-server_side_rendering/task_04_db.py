from flask import Flask, render_template, request
import json
import csv
import sqlite3

app = Flask(__name__)


def read_json():
    with open('products.json', 'r', encoding='utf-8') as file:
        return json.load(file)


def read_csv():
    with open('products.csv', 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        products = []

        for row in reader:
            row['id'] = int(row['id'])
            row['price'] = float(row['price'])
            products.append(row)

        return products


def read_sql():
    conn = sqlite3.connect('products.db')
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()
    cursor.execute('SELECT * FROM Products')

    products = [dict(row) for row in cursor.fetchall()]

    conn.close()

    return products


@app.route('/products')
def products():
    source = request.args.get('source')
    product_id = request.args.get('id')

    try:
        if source == 'json':
            product_list = read_json()

        elif source == 'csv':
            product_list = read_csv()

        elif source == 'sql':
            product_list = read_sql()

        else:
            return render_template(
                'product_display.html',
                error="Wrong source",
                products=[]
            )

        if product_id is not None:
            try:
                product_id = int(product_id)
            except ValueError:
                return render_template(
                    'product_display.html',
                    error="Product not found",
                    products=[]
                )

            product_list = [
                product for product in product_list
                if int(product['id']) == product_id
            ]

            if not product_list:
                return render_template(
                    'product_display.html',
                    error="Product not found",
                    products=[]
                )

        return render_template(
            'product_display.html',
            products=product_list,
            error=None
        )

    except (sqlite3.Error, OSError, ValueError, json.JSONDecodeError, csv.Error):
        return render_template(
            'product_display.html',
            error="Error reading product data",
            products=[]
        )


if __name__ == '__main__':
    app.run(debug=True, port=5000)
