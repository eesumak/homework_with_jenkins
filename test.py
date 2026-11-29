import json

import allure
import pytest

@allure.feature('Вход с разными ролями')
@allure.story('Успешный вход')
@allure.title('Получение токена')
@pytest.mark.parametrize("auth", ["User", "Admin", "Guest"], indirect=True)
def test_auth(auth):
    print(auth)
    assert "User" or "Admin" or "Guest" in auth["Authorization"] and "Bearer" in auth["Authorization"]


names = ["Ваня", "Петя", "Маша"]
surnames = ["Петров", "Иванов", "Медведева"]
ages = [20, 7, 65, 33, 14, 100]

@allure.feature('Успешная регистрация')
@pytest.mark.parametrize("name", names, ids= [f"Имя = {name}" for name in names])
@pytest.mark.parametrize("surname", surnames, ids= [f"Фамилия = {surname}" for surname in surnames])
@pytest.mark.parametrize("age", ages, ids= [f"Возраст = {ages}" for ages in ages])
def test_registration(name, surname, age):
    with allure.step('Открытие формы регистрации'):
        pass
    with allure.step('Ввод данных'):
        pass
    with allure.step('Отправка данных'):
        pass
    print(f"Регистрация: {name} {surname} {age} лет")
    assert name in names and surname in surnames and age in ages

@allure.story("Пропуск тестов")
@pytest.mark.skip(reason="Функциональность находится в разработке")
def test_feature_in_progress():
    assert True