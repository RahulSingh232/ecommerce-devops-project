
import pytest
from app.app import app, cart, orders


@pytest.fixture
def client():
    app.config['TESTING'] = True

    cart.clear()
    orders.clear()

    with app.test_client() as client:
        yield client

    cart.clear()
    orders.clear()


def test_home_api(client):
    response = client.get('/')
    assert response.status_code == 200
    assert response.json['status'] == 'Application is running'


def test_health_api(client):
    response = client.get('/health')
    assert response.status_code == 200
    assert response.json['status'] == 'healthy'


def test_products_api(client):
    response = client.get('/products')
    assert response.status_code == 200
    assert len(response.json) == 4


def test_add_to_cart(client):
    response = client.post('/cart/add/1')
    assert response.status_code == 200
    assert response.json['message'] == 'Product added to cart'
