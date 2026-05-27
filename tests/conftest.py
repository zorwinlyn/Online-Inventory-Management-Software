import pytest
from orders import app, db as _db

@pytest.fixture
def client():
    # Force test configuration mode
    app.config['TESTING'] = True
    # Use an in-memory SQLite setup for automated tests so your real database isn't altered
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    
    with app.app_context():
        _db.create_all()
        yield app.test_client()
        _db.session.remove()
        _db.drop_all()
        