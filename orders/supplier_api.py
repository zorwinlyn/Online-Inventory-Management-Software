from flask import Blueprint, jsonify, request
from orders import db
from orders.models import Supplier

# Give it a unique blueprint name matching our registration hook
supplier_api_bp = Blueprint('supplier_api', __name__, url_prefix='/api')

# 1. READ ALL (GET /api/suppliers)
@supplier_api_bp.route('/suppliers', methods=['GET'])
def get_suppliers():
    suppliers = Supplier.query.all()
    return jsonify([s.to_dict() for s in suppliers]), 200


# 2. READ ONE (GET /api/suppliers/<id>)
@supplier_api_bp.route('/suppliers/<int:supplier_id>', methods=['GET'])
def get_supplier(supplier_id):
    supplier = Supplier.query.get(supplier_id)
    if not supplier:
        return jsonify({"error": "Supplier not found"}), 404
    return jsonify(supplier.to_dict()), 200


# 3. CREATE (POST /api/suppliers)
@supplier_api_bp.route('/suppliers', methods=['POST'])
def create_supplier():
    data = request.get_json() or {}
    
    # Check for missing target fields
    if 'name' not in data or 'email' not in data or 'company' not in data:
        return jsonify({"error": "Missing required fields (name, email, company)"}), 400
        
    new_supplier = Supplier(
        name=data['name'],
        email=data['email'],
        company=data['company']
    )
    db.session.add(new_supplier)
    db.session.commit()
    
    return jsonify(new_supplier.to_dict()), 201


# 4. UPDATE (PUT /api/suppliers/<id>)
@supplier_api_bp.route('/suppliers/<int:supplier_id>', methods=['PUT'])
def update_supplier(supplier_id):
    supplier = Supplier.query.get(supplier_id)
    if not supplier:
        return jsonify({"error": "Supplier not found"}), 404
        
    data = request.get_json() or {}
    
    # Dynamic field assignment adjustments
    supplier.name = data.get('name', supplier.name)
    supplier.email = data.get('email', supplier.email)
    supplier.company = data.get('company', supplier.company)
    
    db.session.commit()
    return jsonify(supplier.to_dict()), 200


# 5. DELETE (DELETE /api/suppliers/<id>)
@supplier_api_bp.route('/suppliers/<int:supplier_id>', methods=['DELETE'])
def delete_supplier(supplier_id):
    supplier = Supplier.query.get(supplier_id)
    if not supplier:
        return jsonify({"error": "Supplier not found"}), 404
        
    db.session.delete(supplier)
    db.session.commit()
    return jsonify({"message": "Supplier successfully deleted"}), 200