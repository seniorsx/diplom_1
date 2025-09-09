import pytest
from praktikum.ingredient import Ingredient

try:
    from praktikum.ingredient_types import IngredientType  # Enum/класс
except Exception:
    try:
        from praktikum.ingredient_types import IngredientTypes as IngredientType  # иной нейминг
    except Exception:
        class IngredientType:  # fallback на константы
            SAUCE = "SAUCE"
            FILLING = "FILLING"


class TestIngredient:
    """Набор тестов для проверки класса Ingredient"""

    @pytest.mark.parametrize("ingredient_type, ingredient_name, ingredient_price", [
        (IngredientType.SAUCE, "Mayo", 15.0),
        (IngredientType.FILLING, "Chicken breast", 135.0),
    ])
    def test_ingredient_properties_access(self, ingredient_type, ingredient_name, ingredient_price):
        """Проверяем корректность создания ингредиента и доступа к его свойствам"""
        test_ingredient = Ingredient(ingredient_type, ingredient_name, ingredient_price)

        assert test_ingredient.get_type() == ingredient_type
        assert test_ingredient.get_name() == ingredient_name
        assert test_ingredient.get_price() == ingredient_price



