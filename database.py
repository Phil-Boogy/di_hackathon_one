import sqlite3
from recipes import Recipe, Ingredient


conn = sqlite3.connect('recipes.db')
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS recipes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        recipe_name TEXT NOT NULL,
        servings INTEGER NOT NULL
    )
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS ingredients (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        unit TEXT NOT NULL,
        price_per_unit REAL NOT NULL
    )
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS recipe_ingredients (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        recipe_id INTEGER NOT NULL,
        ingredient_id INTEGER NOT NULL,
        quantity REAL NOT NULL,
        FOREIGN KEY (recipe_id) REFERENCES recipes(id),
        FOREIGN KEY (ingredient_id) REFERENCES ingredients(id)
    )
''')

conn.commit()
conn.close()

def save_recipe(recipe):
    conn = sqlite3.connect('recipes.db')
    cursor = conn.cursor()
    
    # Insert recipe
    cursor.execute("INSERT INTO recipes (recipe_name, servings) VALUES (?, ?)", 
                   (recipe.recname, recipe.servings))
    recipe_id = cursor.lastrowid
    
    # Save each ingredient
    for ingredient, quantity in recipe.ingredient_list:
        # Check if ingredient exists
        cursor.execute("SELECT id FROM ingredients WHERE name = ?", (ingredient.ingname,))
        result = cursor.fetchone()
        
        if result:
            # Ingredient exists - update price and get id
            ingredient_id = result[0]
            cursor.execute("UPDATE ingredients SET price_per_unit = ?, unit = ? WHERE id = ?",
                          (ingredient.price_per_unit(), ingredient.unit, ingredient_id))
        else:
            # Ingredient doesn't exist - insert it
            cursor.execute("INSERT INTO ingredients (name, unit, price_per_unit) VALUES (?, ?, ?)",
                          (ingredient.ingname, ingredient.unit, ingredient.price_per_unit()))
            ingredient_id = cursor.lastrowid
        
        # Link recipe to ingredient
        cursor.execute("INSERT INTO recipe_ingredients (recipe_id, ingredient_id, quantity) VALUES (?, ?, ?)",
                      (recipe_id, ingredient_id, quantity))
    
    conn.commit()
    conn.close()

def fetch_recipe(recipe_name):
    conn = sqlite3.connect('recipes.db')
    cursor = conn.cursor()
    
    # Get recipe
    cursor.execute("SELECT id, recipe_name, servings FROM recipes WHERE recipe_name = ?", 
                   (recipe_name,))
    result = cursor.fetchone()
    
    if not result:
        conn.close()
        return None
    
    recipe_id, name, servings = result
    
    # Create recipe object
    recipe = Recipe(name, servings)
    
    # Get all ingredients for this recipe
    cursor.execute("""
        SELECT i.name, i.unit, i.price_per_unit, ri.quantity
        FROM ingredients i
        JOIN recipe_ingredients ri ON i.id = ri.ingredient_id
        WHERE ri.recipe_id = ?
    """, (recipe_id,))
    
    ingredients_data = cursor.fetchall()
    
    # Add ingredients to recipe
    for ing_name, unit, price_per_unit, quantity in ingredients_data:
        # Reconstruct ingredient - need to calculate amount from price_per_unit
        # Since we stored price_per_unit, we need to reverse engineer the original amount
        # For simplicity, assume amount = 1 and price = price_per_unit
        ingredient = Ingredient(ing_name, 1, unit, price_per_unit)
        recipe.ingredient_list.append((ingredient, quantity))
    
    conn.close()
    return recipe
