from flask import Flask, render_template, request
import json
import csv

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


@app.route('/products')
def products():
    source = request.args.get('source')
    product_id = request.args.get('id')

    if source == 'json':
        product_list = read_json()

    elif source == 'csv':
        product_list = read_csv()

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


if __name__ == '__main__':
    app.run(debug=True, port=5000)
