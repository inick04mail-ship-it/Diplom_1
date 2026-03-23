import pytest
from unittest.mock import Mock
from praktikum.burger import Burger
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


class TestBurger:
    
    def test_set_buns_sets_bun_attribute(self):
        burger = Burger()
        bun_mock = Mock(spec=Bun)
        burger.set_buns(bun_mock)
        assert burger.bun == bun_mock
    
    @pytest.mark.parametrize('ingredient_type, ingredient_name, ingredient_price', [
        (INGREDIENT_TYPE_SAUCE, "hot sauce", 100),
        (INGREDIENT_TYPE_FILLING, "cutlet", 200),
    ])
    def test_add_ingredient_appends_to_ingredients_list(self, ingredient_type, ingredient_name, ingredient_price):
        burger = Burger()
        ingredient_mock = Mock(spec=Ingredient)
        ingredient_mock.get_type.return_value = ingredient_type
        ingredient_mock.get_name.return_value = ingredient_name
        ingredient_mock.get_price.return_value = ingredient_price
        
        burger.add_ingredient(ingredient_mock)
        
        assert len(burger.ingredients) == 1
        assert burger.ingredients[0] == ingredient_mock
    
    def test_remove_ingredient_removes_by_index(self):
        burger = Burger()
        ingredient_mock1 = Mock(spec=Ingredient)
        ingredient_mock2 = Mock(spec=Ingredient)
        burger.add_ingredient(ingredient_mock1)
        burger.add_ingredient(ingredient_mock2)
        
        burger.remove_ingredient(0)
        
        assert len(burger.ingredients) == 1
        assert burger.ingredients[0] == ingredient_mock2
    
    def test_move_ingredient_changes_position(self):
        burger = Burger()
        ingredient_mock1 = Mock(spec=Ingredient)
        ingredient_mock2 = Mock(spec=Ingredient)
        ingredient_mock3 = Mock(spec=Ingredient)
        burger.add_ingredient(ingredient_mock1)
        burger.add_ingredient(ingredient_mock2)
        burger.add_ingredient(ingredient_mock3)
        
        burger.move_ingredient(2, 0)
        
        assert burger.ingredients[0] == ingredient_mock3
        assert burger.ingredients[1] == ingredient_mock1
        assert burger.ingredients[2] == ingredient_mock2
    
    def test_get_price_calculates_bun_and_ingredients_sum(self):
        burger = Burger()
        bun_mock = Mock(spec=Bun)
        bun_mock.get_price.return_value = 100
        burger.set_buns(bun_mock)
        
        ingredient_mock1 = Mock(spec=Ingredient)
        ingredient_mock1.get_price.return_value = 50
        ingredient_mock2 = Mock(spec=Ingredient)
        ingredient_mock2.get_price.return_value = 150
        burger.add_ingredient(ingredient_mock1)
        burger.add_ingredient(ingredient_mock2)
        
        price = burger.get_price()
        assert price == 400
    
    def test_get_receipt_returns_formatted_string(self):
        burger = Burger()
        
        bun_mock = Mock(spec=Bun)
        bun_mock.get_name.return_value = "black bun"
        bun_mock.get_price.return_value = 100
        burger.set_buns(bun_mock)
        
        sauce_mock = Mock(spec=Ingredient)
        sauce_mock.get_type.return_value = INGREDIENT_TYPE_SAUCE
        sauce_mock.get_name.return_value = "hot sauce"
        sauce_mock.get_price.return_value = 50
        burger.add_ingredient(sauce_mock)
        
        filling_mock = Mock(spec=Ingredient)
        filling_mock.get_type.return_value = INGREDIENT_TYPE_FILLING
        filling_mock.get_name.return_value = "cutlet"
        filling_mock.get_price.return_value = 150
        burger.add_ingredient(filling_mock)
        
        receipt = burger.get_receipt()
        
        assert '(==== black bun ====)' in receipt
        assert '= sauce hot sauce =' in receipt
        assert '= filling cutlet =' in receipt
        assert 'Price: 400' in receipt or 'Price: 400.0' in receipt