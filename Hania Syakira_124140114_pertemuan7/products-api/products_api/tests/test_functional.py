
def test_home_success(testapp):
    res = testapp.get('/', status=200)

    assert res.json == {
        'status': 'ok',
        'service': 'ProductsAPI'
    }


def test_notfound(testapp):
    res = testapp.get('/badurl', status=404)
    assert res.status_code == 404
