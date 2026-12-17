
from marshmallow import ValidationError
from pyramid.view import view_config
from pyramid.httpexceptions import (
    HTTPNotFound,
    HTTPBadRequest,
    HTTPNoContent,
)

from ..services.user import UserService
from ..schemas.user import (
    UserSchema,
    UserCreateSchema,
    UserUpdateSchema,
)


@view_config(
    route_name='api_v1.users',
    request_method='GET',
    renderer='json'
)
def get_users(request):
    users = UserService.get_all(request.dbsession)
    return UserSchema(many=True).dump(users)


@view_config(
    route_name='api_v1.users',
    request_method='POST',
    renderer='json'
)
def create_user(request):
    try:
        payload = request.json_body
        data = UserCreateSchema().load(payload)
    except ValueError:
        raise HTTPBadRequest(
            json={'errors': {'body': ['Invalid JSON']}}
        )
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})

    if UserService.get_by_email(request.dbsession, data['email']):
        raise HTTPBadRequest(
            json={'errors': {'email': ['Email already exists']}}
        )

    user = UserService.create(request.dbsession, data)
    request.response.status = 201
    return UserSchema().dump(user)


@view_config(
    route_name='api_v1.user',
    request_method='GET',
    renderer='json'
)
def get_user(request):
    user = UserService.get_by_id(
        request.dbsession,
        int(request.matchdict['id'])
    )

    if not user:
        raise HTTPNotFound(json={'error': 'User not found'})

    return UserSchema().dump(user)


@view_config(
    route_name='api_v1.user',
    request_method='PUT',
    renderer='json'
)
def update_user(request):
    user = UserService.get_by_id(
        request.dbsession,
        int(request.matchdict['id'])
    )

    if not user:
        raise HTTPNotFound(json={'error': 'User not found'})

    try:
        data = UserUpdateSchema().load(request.json_body)
    except ValueError:
        raise HTTPBadRequest(
            json={'errors': {'body': ['Invalid JSON']}}
        )
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})

    if 'email' in data:
        existing = UserService.get_by_email(
            request.dbsession,
            data['email']
        )

        if existing and existing.id != user.id:
            raise HTTPBadRequest(
                json={'errors': {'email': ['Email already exists']}}
            )

    updated_user = UserService.update(
        request.dbsession,
        user,
        data
    )

    return UserSchema().dump(updated_user)


@view_config(
    route_name='api_v1.user',
    request_method='DELETE'
)
def delete_user(request):
    user = UserService.get_by_id(
        request.dbsession,
        int(request.matchdict['id'])
    )

    if not user:
        raise HTTPNotFound(json={'error': 'User not found'})

    UserService.delete(request.dbsession, user)

    return HTTPNoContent()
