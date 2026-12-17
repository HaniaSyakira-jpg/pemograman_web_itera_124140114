
from marshmallow import ValidationError
from pyramid.view import view_config
from pyramid.httpexceptions import (
    HTTPNotFound,
    HTTPBadRequest,
    HTTPNoContent,
)

from ..services.order import OrderService
from ..services.user import UserService
from ..schemas.order import (
    OrderSchema,
    OrderCreateSchema,
    OrderUpdateSchema,
)


@view_config(
    route_name='api_v1.orders',
    request_method='GET',
    renderer='json'
)
def get_orders(request):
    """Get all orders."""
    orders = OrderService.get_all(request.dbsession)
    return OrderSchema(many=True).dump(orders)


@view_config(
    route_name='api_v1.orders',
    request_method='POST',
    renderer='json'
)
def create_order(request):
    """Create a new order."""
    try:
        payload = request.json_body
        data = OrderCreateSchema().load(payload)
    except ValueError:
        raise HTTPBadRequest(
            json={'errors': {'body': ['Invalid JSON']}}
        )
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})

    user = UserService.get_by_id(
        request.dbsession,
        data['user_id']
    )

    if not user:
        raise HTTPBadRequest(
            json={'errors': {'user_id': ['User does not exist']}}
        )

    order = OrderService.create(request.dbsession, data)
    request.response.status = 201

    return OrderSchema().dump(order)


@view_config(
    route_name='api_v1.order',
    request_method='GET',
    renderer='json'
)
def get_order(request):
    """Get order by ID."""
    order = OrderService.get_by_id(
        request.dbsession,
        int(request.matchdict['id'])
    )

    if not order:
        raise HTTPNotFound(json={'error': 'Order not found'})

    return OrderSchema().dump(order)


@view_config(
    route_name='api_v1.order',
    request_method='PUT',
    renderer='json'
)
def update_order(request):
    """Update an existing order."""
    order = OrderService.get_by_id(
        request.dbsession,
        int(request.matchdict['id'])
    )

    if not order:
        raise HTTPNotFound(json={'error': 'Order not found'})

    try:
        data = OrderUpdateSchema().load(request.json_body)
    except ValueError:
        raise HTTPBadRequest(
            json={'errors': {'body': ['Invalid JSON']}}
        )
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})

    updated_order = OrderService.update(
        request.dbsession,
        order,
        data
    )

    return OrderSchema().dump(updated_order)


@view_config(
    route_name='api_v1.order',
    request_method='DELETE'
)
def delete_order(request):
    """Delete an order."""
    order = OrderService.get_by_id(
        request.dbsession,
        int(request.matchdict['id'])
    )

    if not order:
        raise HTTPNotFound(json={'error': 'Order not found'})

    OrderService.delete(request.dbsession, order)

    return HTTPNoContent()
