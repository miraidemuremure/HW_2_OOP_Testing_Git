import pytest
from recipes import Ingredient, Recipe, ShoppingList


def test_ingredient_create():
    ing = Ingredient("Мука", 500, "г")

    assert ing.name == "Мука"
    assert ing.quantity == 500.0
    assert ing.unit == "г"


def test_ingredient_str():
    ing = Ingredient("Мука", 500, "г")

    assert str(ing) == "Мука: 500.0 г"


def test_ingredient_eq_same_name_unit():
    a = Ingredient("Мука", 500, "г")
    b = Ingredient("Мука", 100, "г")

    assert a == b


def test_ingredient_not_eq_name():
    a = Ingredient("Мука", 500, "г")
    b = Ingredient("Сахар", 500, "г")

    assert a != b


def test_ingredient_not_eq_unit():
    a = Ingredient("Мука", 500, "г")
    b = Ingredient("Мука", 500, "кг")

    assert a != b



def test_recipe_create():
    ing = Ingredient("Мука", 500, "г")
    r = Recipe("Пицца", [ing])

    assert r.title == "Пицца"
    assert r.ingredients == [ing]


def test_add_ingredient_new():
    r = Recipe("Пицца")

    r.add_ingredient(Ingredient("Мука", 500, "г"))

    assert len(r.ingredients) == 1


def test_add_ingredient_merge():
    r = Recipe("Пицца")

    r.add_ingredient(Ingredient("Мука", 500, "г"))
    r.add_ingredient(Ingredient("Мука", 100, "г"))

    assert len(r.ingredients) == 1
    assert r.ingredients[0].quantity == 600


def test_scale_new_object():
    r = Recipe("Пицца", [Ingredient("Мука", 500, "г")])

    scaled = r.scale(2)

    assert scaled is not r


def test_scale_values():
    r = Recipe("Пицца", [Ingredient("Мука", 500, "г")])

    scaled = r.scale(2)

    assert scaled.ingredients[0].quantity == 1000
    assert r.ingredients[0].quantity == 500


def test_scale_error():
    r = Recipe("Пицца", [Ingredient("Мука", 500, "г")])

    with pytest.raises(ValueError):
        r.scale(0)


def test_len_recipe():
    r = Recipe("Пицца")

    r.add_ingredient(Ingredient("Мука", 500, "г"))
    r.add_ingredient(Ingredient("Сахар", 100, "г"))

    assert len(r) == 2


def test_add_recipe():
    r = Recipe("Пицца", [Ingredient("Мука", 500, "г")])

    s = ShoppingList()
    s.add_recipe(r, 1)

    assert len(s._items) == 1


def test_add_recipe_error():
    r = Recipe("Пицца", [Ingredient("Мука", 500, "г")])

    s = ShoppingList()

    with pytest.raises(ValueError):
        s.add_recipe(r, 0)


def test_remove_recipe():
    r = Recipe("Пицца", [Ingredient("Мука", 500, "г")])

    s = ShoppingList()
    s.add_recipe(r, 1)

    s.remove_recipe("Пицца")

    assert s._items == []


def test_remove_non_existing():
    s = ShoppingList()

    s.remove_recipe("Нет")

    assert s._items == []


def test_get_list_sum_and_sort():
    r1 = Recipe("Пицца", [Ingredient("Мука", 500, "г")])
    r2 = Recipe("Хлеб", [Ingredient("Мука", 300, "г")])

    s = ShoppingList()
    s.add_recipe(r1, 1)
    s.add_recipe(r2, 1)

    result = s.get_list()

    assert len(result) == 1
    assert result[0].quantity == 800


def test_get_list_sorted():
    r = Recipe("Пицца", [
        Ingredient("Сахар", 100, "г"),
        Ingredient("Мука", 500, "г")
    ])

    s = ShoppingList()
    s.add_recipe(r, 1)

    result = s.get_list()

    assert result[0].name == "Мука"
    assert result[1].name == "Сахар"


def test_add_shopping_lists():
    r1 = Recipe("Пицца", [Ingredient("Мука", 500, "г")])
    r2 = Recipe("Хлеб", [Ingredient("Сахар", 100, "г")])

    a = ShoppingList()
    b = ShoppingList()

    a.add_recipe(r1, 1)
    b.add_recipe(r2, 1)

    merged = a + b

    assert len(merged._items) == 2
    assert len(a._items) == 1
    assert len(b._items) == 1