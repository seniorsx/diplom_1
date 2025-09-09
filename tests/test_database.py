from praktikum.database import Database
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient


class TestDatabase:
    """Тестовый класс для проверки функциональности базы данных продуктов"""

    def test_database_provides_valid_product_collections(self):
        """Проверяем что база данных возвращает корректные коллекции булочек и ингредиентов"""
        product_database = Database()
        available_buns = product_database.available_buns()
        available_ingredients = product_database.available_ingredients()

        # Проверяем что возвращаются списки с объектами правильных типов
        assert isinstance(available_buns, list) and all(isinstance(bun_item, Bun) for bun_item in available_buns)
        assert isinstance(available_ingredients, list) and all(isinstance(ingredient_item, Ingredient) for ingredient_item in available_ingredients)

        # Проверяем что коллекции не пустые
        assert available_buns and available_ingredients
