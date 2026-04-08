from flask import Flask, jsonify
from datetime import datetime, timedelta

app = Flask(__name__)

@app.route('/api/companies/<int:company_id>/alerts/low-stock', methods=['GET'])
def low_stock_alerts(company_id):
    try:
        alerts = []
        last_30_days = datetime.utcnow() - timedelta(days=30)

        # 1. Get all warehouses of the company
        warehouses = Warehouse.query.filter_by(company_id=company_id).all()

        for warehouse in warehouses:

            # 2. Get inventory in this warehouse
            inventory_list = Inventory.query.filter_by(
                warehouse_id=warehouse.id
            ).all()

            for inv in inventory_list:

                product = Product.query.get(inv.product_id)

                # 3. Check recent sales
                sales_count = InventoryLog.query.filter(
                    InventoryLog.product_id == product.id,
                    InventoryLog.change_type == 'SALE',
                    InventoryLog.created_at >= last_30_days
                ).count()

                if sales_count == 0:
                    continue

                # 4. Check low stock
                threshold = product.low_stock_threshold or 10

                if inv.quantity >= threshold:
                    continue

                # 5. Calculate days until stockout
                avg_sales = max(sales_count / 30, 1)
                days_left = int(inv.quantity / avg_sales)

                # 6. Get supplier
                supplier_data = None
                mapping = SupplierProduct.query.filter_by(product_id=product.id).first()

                if mapping:
                    supplier = Supplier.query.get(mapping.supplier_id)
                    supplier_data = {
                        "id": supplier.id,
                        "name": supplier.name,
                        "contact_email": supplier.contact_email
                    }

                # 7. Add alert
                alerts.append({
                    "product_id": product.id,
                    "product_name": product.name,
                    "sku": product.sku,
                    "warehouse_id": warehouse.id,
                    "warehouse_name": warehouse.name,
                    "current_stock": inv.quantity,
                    "threshold": threshold,
                    "days_until_stockout": days_left,
                    "supplier": supplier_data
                })

        return jsonify({
            "alerts": alerts,
            "total_alerts": len(alerts)
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500