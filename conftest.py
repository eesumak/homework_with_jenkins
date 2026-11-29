import pytest


@pytest.fixture
def auth(request):
    # Переменная request.param получает значение из декоратора теста
    user_role = request.param
    headers = {"Authorization": f"Bearer token {user_role}"}
    yield headers
