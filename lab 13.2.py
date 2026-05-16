class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name= restaurant_name
        self.cuisine_type= cuisine_type

    def describe_restaurant(self):
        print(f"Restaurant name: {self.restaurant_name}")
        print(f"Cuisine type:{self.cuisine_type}")

    def open_restaurant(self):
        print(f"{self.restaurant_name} открыт")

Restaurantone= Restaurant("Jonkler jamboree", "american")
Restauranttwo= Restaurant("Pancakes and bears", "Russian")
Restaurantthree= Restaurant("Onigiri palace", "Japanese")

Restaurantone.describe_restaurant()
Restauranttwo.describe_restaurant()
Restaurantthree.describe_restaurant()