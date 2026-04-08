from flask import Flask, request, jsonify
from decimal import Decimal

app = Flask(__name__)

@app.route('/api/products', methods=['POST'])
def create_product():
    data = request.json

    # 1. Validation
    if not data or 'name' not in data or 'sku' not in data or 'price' not in data:
        return jsonify({"error": "name, sku, price required"}), 400

    try:
        # 2. SKU uniqueness
        if Product.query.filter_by(sku=data['sku']).first():
            return jsonify({"error": "SKU already exists"}), 400

        # 3. Safe price
        price = Decimal(str(data['price']))

        # 4. Create product
        product = Product(
            name=data['name'],
            sku=data['sku'],
            price=price
        )

        db.session.add(product)
        db.session.flush()  # get product.id

        # 5. Optional inventory
        if 'warehouse_id' in data:
            inventory = Inventory(
                product_id=product.id,
                warehouse_id=data['warehouse_id'],
                quantity=data.get('initial_quantity', 0)
            )
            db.session.add(inventory)

        # 6. Single commit
        db.session.commit()

        return jsonify({
            "message": "Product created",
            "product_id": product.id
        }), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500