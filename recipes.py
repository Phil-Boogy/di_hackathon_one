class Ingredient:
    def __init__(self, ingname, amount, unit, price):
        self.ingname = ingname
        self.amount = amount
        self.unit = unit
        self.price = price
    
    def price_per_unit (self):
        return (self.price/self.amount)
    

class Recipe:
    def __init__ (self, recname, servings):
        self.ingredient_list = []
        self.recname = recname
        self.servings = servings
    
    def total_cost(self):
        cost = 0
        for ingredient, amount in self.ingredient_list:
            cost += (ingredient.price_per_unit() * amount)
        return cost
    
    def serving_cost (self):
        return self.total_cost()/self.servings
    
    

spaghetti = Ingredient ("Spaghetti", 200, "g", 2.99)
bolognese = Recipe ("bolognese", 4)
print(spaghetti.price_per_unit())
print(bolognese.serving_cost())
print(bolognese.total_cost())