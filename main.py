from recipes import Recipe, Ingredient
from database import save_recipe, fetch_recipe


def new_recipe(recipe_name, servings):
    recipe_name_clean = recipe_name.lower().strip()
    recipe = Recipe(recipe_name_clean, servings)
    return recipe

def new_ingredient (ingname, amount, unit, price):
    ingname_clean = ingname.lower().strip()
    ingredient = Ingredient(ingname_clean, amount, unit, price)
    return ingredient

def update_list(recipe, ingredient, recipe_amount):
    recipe.ingredient_list.append((ingredient, recipe_amount))
    
def main_menu():
    new_or_saved = input ('''
                        Create a new recipe (N)\n
                        View a saved recipe (S)\n
                        Exit (X):  
                       ''').upper()
    return new_or_saved

def recipe_input():
    user_recipe_name = input("Recipe name: ")
    user_servings = float(input("How many servings: "))
    return user_recipe_name, user_servings

def ingredient_input():
    ingname = input("Ingredient name: ")
    amount = float(input("Store amount: "))
    unit = input("Unit: ")
    price = float(input("Price: ₪ "))
    recipe_amount = float(input("Amount needed for recipe: "))
    return ingname, amount, unit, price, recipe_amount

# def fetch_recipe(recipe_name):
#     # to do: implement database lookup
#     return None

def recipe_query():
    query = input("Type the recipe name: ")
    # fetch_recipe would be a database function you write later
    saved_recipe = fetch_recipe(query)  
    if saved_recipe:
        display_recipe(saved_recipe)
    else:
        print("Recipe not found")

def display_recipe(recipe):
    print(f"\nRecipe name: {recipe.recname}")
    print(f"Servings: {recipe.servings}")
    print("\nIngredients:")
    for ingredient, amount in recipe.ingredient_list:
        print(f"- {ingredient.ingname}: {amount} {ingredient.unit}")
    print(f"\nTotal cost: ₪{recipe.total_cost():.2f}")
    print(f"Cost per serving: ₪{recipe.serving_cost():.2f}")

while True:
    user_choice = main_menu()
    if user_choice == "N":
        user_recipe_name, user_servings = recipe_input()
        recipe = new_recipe(user_recipe_name, user_servings)
        while True:
            ingname, amount, unit, price, recipe_amount = ingredient_input()
            ingredient = new_ingredient(ingname, amount, unit, price)
            update_list(recipe, ingredient, recipe_amount) 
            add_another = input("Add another ingredient (Y/N): ").upper()
            if add_another == "N":
                break
        display_recipe(recipe)
        save_recipe(recipe)
        print("Recipe saved!")

    elif user_choice == "S":
        recipe_query()

    else:
        break

