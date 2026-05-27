import pytest

# 1. READ ALL - Initial state should return an empty array list
def test_get_suppliers_empty(client):
    response = client.get('/api/suppliers')
    assert response.status_code == 200
    assert response.get_json() == []

# 2. CREATE - Happy Path (Success)
def test_create_supplier_success(client):
    payload = {
        "name": "Global Tech Logistics",
        "email": "info@globaltech.com",
        "company": "Global Tech"
    }
    response = client.post('/api/suppliers', json=payload)
    assert response.status_code == 201
    
    data = response.get_json()
    assert data["id"] == 1
    assert data["name"] == "Global Tech Logistics"

# 3. CREATE - Negative Path (Missing Required Fields Validation)
def test_create_supplier_missing_fields(client):
    payload = {
        "name": "Faulty Vendor Inc"
        # Missing email and company fields on purpose
    }
    response = client.post('/api/suppliers', json=payload)
    assert response.status_code == 400
    assert "error" in response.get_json()

# 4. READ ONE - Happy Path
def test_get_single_supplier_success(client):
    # Populate a record first
    client.post('/api/suppliers', json={"name": "Alpha", "email": "a@test.com", "company": "Alpha Corp"})
    
    response = client.get('/api/suppliers/1')
    assert response.status_code == 200
    assert response.get_json()["name"] == "Alpha"

# 5. READ ONE - Negative Path (Non-existent Record)
def test_get_single_supplier_not_found(client):
    response = client.get('/api/suppliers/999')
    assert response.status_code == 404

# 6. UPDATE - Happy Path
def test_update_supplier_success(client):
    client.post('/api/suppliers', json={"name": "Alpha", "email": "a@test.com", "company": "Alpha Corp"})
    
    update_payload = {"name": "Alpha Beta Consolidated"}
    response = client.put('/api/suppliers/1', json=update_payload)
    assert response.status_code == 200
    assert response.get_json()["name"] == "Alpha Beta Consolidated"

# 7. UPDATE - Negative Path (ID Not Found)
def test_update_supplier_not_found(client):
    response = client.put('/api/suppliers/999', json={"name": "Ghost"})
    assert response.status_code == 404

# 8. DELETE - Happy Path
def test_delete_supplier_success(client):
    client.post('/api/suppliers', json={"name": "Alpha", "email": "a@test.com", "company": "Alpha Corp"})
    
    response = client.delete('/api/suppliers/1')
    assert response.status_code == 200
    assert "successfully deleted" in response.get_json()["message"]

# 9. DELETE - Negative Path (ID Not Found)
def test_delete_supplier_not_found(client):
    response = client.delete('/api/suppliers/999')
    assert response.status_code == 404