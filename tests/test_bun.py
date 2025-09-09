import pytest
from praktikum.bun import Bun


class TestBun:
    """Тесты для класса Bun - модель булочки для бургера"""

    @pytest.mark.parametrize("bun_name, bun_price", [
        ("sesame bun", 95.5),
        ("whole wheat bun", 52.0),
        ("Ржаная булочка", 1.0),
    ])
    def test_bun_initialization_and_getters(self, bun_name, bun_price):
        """Тест создания булочки и проверки геттеров"""
        test_bun = Bun(bun_name, bun_price)

        assert test_bun.get_name() == bun_name
        assert test_bun.get_price() == bun_price


