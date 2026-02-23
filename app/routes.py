from flask import Blueprint, render_template
from .models import Product

main = Blueprint('main', __name__)

@main.route('/products')
def products():
    all_products = Product.query.all()
    return render_template('products.html', products=all_products)

@main.route('/product/<int:id>')
def product_detail(id):
    product = Product.query.get(id)
    return render_template('product_detail.html', product=product)