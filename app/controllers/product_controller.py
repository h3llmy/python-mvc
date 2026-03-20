from flask import Blueprint, render_template, request, redirect, url_for
from .. import db
from ..models import Product

product_bp = Blueprint('product', __name__, url_prefix='/products')

@product_bp.route('/')
def list_products():
    products = Product.query.all()
    return render_template('product/list.html', products=products)

@product_bp.route('/create', methods=['GET', 'POST'])
def create_product():
    if request.method == 'POST':
        name = request.form['name']
        price = float(request.form['price'])
        description = request.form['description']
        
        new_product = Product(name=name, price=price, description=description)
        db.session.add(new_product)
        db.session.commit()
        return redirect(url_for('product.list_products'))
    
    return render_template('product/create.html')

@product_bp.route('/<int:id>')
def product_detail(id):
    product = Product.query.get_or_404(id)
    return render_template('product/detail.html', product=product)

@product_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_product(id):
    product = Product.query.get_or_404(id)
    if request.method == 'POST':
        product.name = request.form['name']
        product.price = float(request.form['price'])
        product.description = request.form['description']
        
        db.session.commit()
        return redirect(url_for('product.list_products'))
    
    return render_template('product/edit.html', product=product)

@product_bp.route('/delete/<int:id>', methods=['POST'])
def delete_product(id):
    product = Product.query.get_or_404(id)
    db.session.delete(product)
    db.session.commit()
    return redirect(url_for('product.list_products'))
