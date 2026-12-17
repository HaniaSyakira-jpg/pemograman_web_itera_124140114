
def test_create_user_endpoint(testapp):
    response = testapp.post_json(
        '/api/v1/users',
        {
            'name': 'Test User',
            'email': 'testuser@example.com'
        },
        status=201
    )

    assert response.json['id'] is not None
    assert response.json['name'] == 'Test User'


def test_create_order_invalid_quantity(testapp):
    response = testapp.post_json(
        '/api/v1/orders',
        {
            'user_id': 999,
            'product_name': 'Laptop',
            'quantity': 0,
            'total_price': 20000000,
            'status': 'pending'
        },
        status=400
    )

    assert 'errors' in response.json

def test_create_order_endpoint(testapp):
    user_response = testapp.post_json(
        '/api/v1/users',
        {
            'name': 'Order User',
            'email': 'orderuser@example.com'
        },
        status=201
    )

    user_id = user_response.json['id']

    response = testapp.post_json(
        '/api/v1/orders',
        {
            'user_id': user_id,
            'product_name': 'Laptop',
            'quantity': 2,
            'total_price': 20000000,
            'status': 'pending'
        },
        status=201
    )

    assert response.json['user_id'] == user_id
    assert response.json['product_name'] == 'Laptop'