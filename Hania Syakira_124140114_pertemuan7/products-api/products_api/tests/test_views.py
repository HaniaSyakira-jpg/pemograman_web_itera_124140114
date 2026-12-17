
from products_api.views.default import home
from products_api.views.notfound import notfound_view


def test_home_success(app_request):
    info = home(app_request)

    assert app_request.response.status_int == 200
    assert info == {
        'status': 'ok',
        'service': 'ProductsAPI'
    }


def test_notfound_view(app_request):
    info = notfound_view(app_request)

    assert app_request.response.status_int == 404
    assert info == {}
