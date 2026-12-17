
def includeme(config):
    """Configure application routes."""

    config.add_static_view(
        'static',
        'static',
        cache_max_age=3600
    )

    # Home
    config.add_route('home', '/')
    config.add_view(
        'products_api.views.default.home',
        route_name='home',
        renderer='json'
    )

    # Product API
    config.add_route(
        'api_v1.products',
        '/api/v1/products'
    )
    config.add_route(
        'api_v1.product',
        r'/api/v1/products/{id:\d+}'
    )

    # User API
    config.add_route(
        'api_v1.users',
        '/api/v1/users'
    )
    config.add_route(
        'api_v1.user',
        r'/api/v1/users/{id:\d+}'
    )

    # Order API
    config.add_route(
        'api_v1.orders',
        '/api/v1/orders'
    )
    config.add_route(
        'api_v1.order',
        r'/api/v1/orders/{id:\d+}'
    )
