from .. import db

class Product(db.Model):
    __tablename__ = 'products'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)
    description = db.Column(db.Text)
    
    def __init__(self, name, price, description):
        self.name = name
        self.price = price
        self.description = description
    
    def __repr__(self):
        return f'<Product {self.name}>'
