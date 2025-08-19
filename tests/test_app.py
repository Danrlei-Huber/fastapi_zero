from http import HTTPStatus as HttpStatus

from fastapi.testclient import TestClient

from fast_api_zero.app import app


def test_deve_retornar_ola_mundo():
    client = TestClient(app)

    response = client.get('/')
    assert response.status_code == HttpStatus.OK
    assert response.json() == {'message': 'ola, mundo!'}
