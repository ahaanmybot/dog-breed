class dogbreed():
    def __init__(self, breed, dog):
        self.breed = breed
        self.dog = dog
    def __str__(self):        return f"{self.dog} is a {self.breed}"   
dog1 = dogbreed("Labrador", "Buddy")
print(dog1)
dog2 = dogbreed("Poodle", "Charlie")
print(dog2)
dog3 = dogbreed("Bulldog", "Max")
print(dog3)
