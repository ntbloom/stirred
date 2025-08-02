import pytest
from pathlib import Path
import sqlite3

from src.drinkbase import DrinkBase

DATABASE = Path(__file__).parent.parent.joinpath("drinkbase.db")


@pytest.fixture(scope="class")
def drinkbase() -> DrinkBase:
    return DrinkBase(DATABASE)


def pytest_generate_tests(metafunc: pytest.Metafunc) -> None:
    fixturename = "every_drink"
    if fixturename in metafunc.fixturenames:
        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()
        query = cursor.execute("SELECT DISTINCT name FROM recipes").fetchall()
        drinks = list(drink[0] for drink in query)
        for drink in ("Negroni", "Americano", "Zim Zala Bim"):
            assert drink in drinks, "didn't get full drink list"
        assert len(drinks) > 134, "missing some drinks"
        metafunc.parametrize(fixturename, drinks, ids=drinks)
        cursor.close()
        conn.close()


class TestDrinkParameters:
    def test_calc_brightness(self, drinkbase: DrinkBase, every_drink: str) -> None:
        # TODO: add brightness to these ingredients!
        assert drinkbase.calc_brightness(every_drink) >= 0.0

    def test_calc_sweetness(self, drinkbase: DrinkBase, every_drink: str) -> None:
        # TODO: add sweetness to these ingredients!
        assert drinkbase.calc_sweetness(every_drink) >= 0.0

    def test_calc_alcohol_units(self, drinkbase: DrinkBase, every_drink: str) -> None:
        assert drinkbase.calc_alcohol_units(every_drink)

    def test_get_style(self, drinkbase: DrinkBase, every_drink: str) -> None:
        assert drinkbase.get_style(every_drink)

    def test_get_glass(self, drinkbase: DrinkBase, every_drink: str) -> None:
        assert drinkbase.get_glass(every_drink)

    def test_get_garnish(self, drinkbase: DrinkBase, every_drink: str) -> None:
        assert drinkbase.get_garnish(every_drink)

    def test_get_notes(self, drinkbase: DrinkBase, every_drink: str) -> None:
        notes = drinkbase.get_notes(every_drink)
        assert notes or notes == ""

    def test_get_recipe(self, drinkbase: DrinkBase, every_drink: str) -> None:
        assert drinkbase.get_recipe(every_drink)

    def test_get_build(self, drinkbase: DrinkBase, every_drink: str) -> None:
        assert drinkbase.get_build(every_drink)


class TestDrinkbase:
    def test_database_exists(self) -> None:
        assert DATABASE.exists(), "can't find database, is it built?"

    def test_all_drinks(self, drinkbase: DrinkBase) -> None:
        """Test all drinks"""
        drinks = drinkbase.send_all_drinks()
        assert "Negroni" in drinks
        assert "Pink Gin" in drinks

    def test_ing_search(self, drinkbase: DrinkBase) -> None:
        """Test ingredient search"""
        drinks = drinkbase.ing_search("vermouth")
        assert "Negroni" in drinks
        assert "Pink Gin" not in drinks

    def test_ing_string(self, drinkbase: DrinkBase) -> None:
        ingredients = drinkbase.get_ing_string("Negroni")
        assert ingredients == "Campari | gin | sweet vermouth"

    def test_get_recipe(self, drinkbase: DrinkBase) -> None:
        recipe = drinkbase.get_recipe("Negroni")
        ingredients = [item["Ingredient"] for item in recipe]
        for ingredient in ["Campari", "gin", "sweet vermouth"]:
            assert ingredient in ingredients

    def test_name_search(self, drinkbase: DrinkBase) -> None:
        names = drinkbase.name_search("Martini")
        assert "Martini" in names
        assert "Martinez" not in names

    def test_get_build(self, drinkbase: DrinkBase) -> None:
        build = drinkbase.get_build("Negroni")
        for word in ["glass", "Garnish", "ice"]:
            assert word in build

    def test_send_data(self, drinkbase: DrinkBase) -> None:
        data = drinkbase.send_data("Negroni")
        for selected_keys in ["ABV", "Glass", "Garnish", "Volume"]:
            assert selected_keys in data
