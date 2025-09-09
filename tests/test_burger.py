from praktikum.bun import Bun
from praktikum.burger import Burger
from praktikum.ingredient import Ingredient

try:
    from praktikum.ingredient_types import IngredientType
except Exception:
    try:
        from praktikum.ingredient_types import IngredientTypes as IngredientType
    except Exception:
        class IngredientType:
            SAUCE = "SAUCE"
            FILLING = "FILLING"


def test_burger_calculates_bun_price_correctly():
    """Проверяем правильность расчета цены булочки (удваивается)"""
    test_burger = Burger()
    test_bun = Bun("brioche bun", 75.0)
    test_burger.set_buns(test_bun)
    # булочка учитывается дважды (верх и низ)
    assert test_burger.get_price() == 150.0


def test_ingredient_manipulations_and_total_cost():
    """Тестируем добавление, перемещение, удаление ингредиентов и расчет общей стоимости"""
    test_burger = Burger()
    test_burger.set_buns(Bun("sourdough bun", 85.0))

    sauce_ingredient = Ingredient(IngredientType.SAUCE, "Chipotle sauce", 25.0)
    meat_ingredient = Ingredient(IngredientType.FILLING, "Turkey patty", 140.0)
    cheese_ingredient = Ingredient(IngredientType.FILLING, "Swiss cheese", 35.0)

    test_burger.add_ingredient(sauce_ingredient)  # позиция 0
    test_burger.add_ingredient(meat_ingredient)   # позиция 1
    test_burger.add_ingredient(cheese_ingredient) # позиция 2

    # перемещаем сыр с позиции 2 на позицию 0
    test_burger.move_ingredient(2, 0)
    assert test_burger.ingredients[0] is cheese_ingredient
    assert test_burger.ingredients[1] is sauce_ingredient
    assert test_burger.ingredients[2] is meat_ingredient

    # удаляем соус (теперь на позиции 1)
    test_burger.remove_ingredient(1)
    assert test_burger.ingredients == [cheese_ingredient, meat_ingredient]

    # финальная цена: булочка*2 + сыр + мясо = 85*2 + 35 + 140 = 345
    assert test_burger.get_price() == 345.0


def test_receipt_generation_format_and_content():
    """Проверяем правильность генерации чека с правильным форматированием"""
    test_burger = Burger()
    test_burger.set_buns(Bun("rye bun", 60.0))
    test_ingredient = Ingredient(IngredientType.SAUCE, "Garlic aioli", 8.0)
    test_burger.add_ingredient(test_ingredient)

    generated_receipt = test_burger.get_receipt()
    # проверяем наличие булочки в формате заголовка
    assert "(==== rye bun ====)" in generated_receipt
    # тип ингредиента должен быть в нижнем регистре
    assert "= sauce Garlic aioli =" in generated_receipt
    # итоговая стоимость должна присутствовать
    assert f"Price: {test_burger.get_price()}" in generated_receipt


def test_price_calculation_with_mock_objects():
    """Тестируем расчет стоимости с использованием простых mock-объектов"""
    class MockItem:
        """Простой mock-объект для имитации булочек и ингредиентов"""
        def __init__(self, cost, item_name="TestItem", item_type="SAUCE"):
            self._cost = cost
            self._name = item_name
            self._type = item_type

        def get_price(self):
            return self._cost

        def get_name(self):
            return self._name

        def get_type(self):
            return self._type

    test_burger = Burger()
    test_burger.set_buns(MockItem(12))        # булочка удваивается = 24
    test_burger.add_ingredient(MockItem(4))   # первый ингредиент
    test_burger.add_ingredient(MockItem(9))   # второй ингредиент

    expected_total = 24 + 4 + 9  # 37
    assert test_burger.get_price() == expected_total
