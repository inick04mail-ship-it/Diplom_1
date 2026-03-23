import pytest
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


class TestIngredient:
    
    @pytest.mark.parametrize('ingredient_type, name, price', [
        (INGREDIENT_TYPE_SAUCE, "hot sauce", 100),
        (INGREDIENT_TYPE_FILLING, "cutlet", 200),
    ])
    def test_ingredient_creation_sets_type(self, ingredient_type, name, price):
        ingredient = Ingredient(ingredient_type, name, price)
        assert ingredient.type == ingredient_type
    
    @pytest.mark.parametrize('ingredient_type, name, price', [
        (INGREDIENT_TYPE_SAUCE, "hot sauce", 100),
        (INGREDIENT_TYPE_FILLING, "cutlet", 200),
    ])
    def test_ingredient_creation_sets_name(self, ingredient_type, name, price):
        ingredient = Ingredient(ingredient_type, name, price)
        assert ingredient.name == name
    
    @pytest.mark.parametrize('ingredient_type, name, price', [
        (INGREDIENT_TYPE_SAUCE, "hot sauce", 100),
        (INGREDIENT_TYPE_FILLING, "cutlet", 200),
    ])
    def test_ingredient_creation_sets_price(self, ingredient_type, name, price):
        ingredient = Ingredient(ingredient_type, name, price)
        assert ingredient.price == price
    
    def test_get_price_returns_correct_price(self):
        ingredient = Ingredient(INGREDIENT_TYPE_SAUCE, "sour cream", 150)
        assert ingredient.get_price() == 150
    
    def test_get_name_returns_correct_name(self):
        ingredient = Ingredient(INGREDIENT_TYPE_FILLING, "dinosaur", 200)
        assert ingredient.get_name() == "dinosaur"
    
    def test_get_type_returns_correct_type(self):
        ingredient = Ingredient(INGREDIENT_TYPE_SAUCE, "chili sauce", 300)
        assert ingredient.get_type() == INGREDIENT_TYPE_SAUCE