class Pizza:
    def __init__(self, size=None, cheese=False, pepperoni=False, bacon=False):
        self.size = size
        self.cheese = cheese
        self.pepperoni = pepperoni
        self.bacon = bacon

    def __str__(self):
        return f"Pizza(size={self.size}, cheese={self.cheese}, pepperoni={self.pepperoni}, bacon={self.bacon})"

# === Direct Usage ===

# Veg pizza
veg_pizza = Pizza(size="Medium", cheese=True)
print(veg_pizza)

# Meat pizza
meat_pizza = Pizza(size="Large", cheese=True, pepperoni=True, bacon=True)
print(meat_pizza)
