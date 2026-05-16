class RestaurantandRating:
    def __init__(self, restaurant_name, cuisine_type, initial_rating):
        self.restaurant_name= restaurant_name
        self.cuisine_type= cuisine_type
        self.rating= initial_rating

    def describe_restaurant(self):
        print(f"Restaurant name: {self.restaurant_name}")
        print(f"Cuisine type:{self.cuisine_type}")
        print(f"Current Rating:{self.rating}/10")

    def rating_update(self, new_rating):
        self.rating=new_rating
        print(f"Rating updated to: {self.rating}")

    def open_restaurant(self):
        print(f"{self.restaurant_name} открыт")

newRestaurant = RestaurantandRating("Peppinos pizza", "italian", 4.7)

newRestaurant.describe_restaurant()
newRestaurant.rating_update(4.9)