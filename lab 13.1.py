class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name= restaurant_name
        self.cuisine_type= cuisine_type

    def describe_restaurant(self):
        print(f"Restaurant name: {self.restaurant_name}")
        print(f"Cuisine type:{self.cuisine_type}")

    def open_restaurant(self):
        print(f"{self.restaurant_name} открыт")

newRestaurant = Restaurant("Peppinos pizza", "italian")

print(f"Attribute 1: {newRestaurant.restaurant_name}")
print(f"Attribute 2: {newRestaurant.cuisine_type}")

newRestaurant.describe_restaurant()
newRestaurant.open_restaurant()



