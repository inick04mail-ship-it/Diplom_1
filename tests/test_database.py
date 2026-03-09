from praktikum.database import Database
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient


class TestDatabase:
    
    def test_database_initialization(self):
        db = Database()
        assert len(db.buns) > 0
        assert len(db.ingredients) > 0
    
    def test_available_buns(self):
        db = Database()
        buns = db.available_buns()
        assert isinstance(buns, list)
        assert len(buns) == 3
        for bun in buns:
            assert isinstance(bun, Bun)
    
    def test_available_ingredients(self):
        db = Database()
        ingredients = db.available_ingredients()
        assert isinstance(ingredients, list)
        assert len(ingredients) == 6
        for ingredient in ingredients:
            assert isinstance(ingredient, Ingredient)