from praktikum.database import Database
from praktikum.burger import Burger
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient


class TestApplication:
    
    def test_database_returns_buns_for_burger(self):
        """Тест: база данных поставляет булки для бургера"""
        db = Database()
        burger = Burger()
        
        buns = db.available_buns()
        burger.set_buns(buns[0])
        
        assert burger.bun is not None
        assert isinstance(burger.bun, Bun)
    
    def test_database_returns_ingredients_for_burger(self):
        """Тест: база данных поставляет ингредиенты для бургера"""
        db = Database()
        burger = Burger()
        
        ingredients = db.available_ingredients()
        burger.add_ingredient(ingredients[0])
        
        assert len(burger.ingredients) == 1
        assert isinstance(burger.ingredients[0], Ingredient)
    
    def test_burger_can_be_assembled_from_database_data(self):
        """Тест: бургер собирается из данных базы"""
        db = Database()
        burger = Burger()
        
        buns = db.available_buns()
        ingredients = db.available_ingredients()
        
        burger.set_buns(buns[0])
        burger.add_ingredient(ingredients[0])
        burger.add_ingredient(ingredients[1])
        
        assert burger.bun is not None
        assert len(burger.ingredients) == 2
        assert burger.get_price() > 0