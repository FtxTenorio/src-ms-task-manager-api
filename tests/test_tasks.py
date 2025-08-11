def test_root(client):
    response = client.get('/')

    assert response.json() == {'message': 'Hello World!'}
