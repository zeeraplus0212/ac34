class dog:

    # constructor
    def __init__(self, breed, color):
        self.breed = breed
        self.color = color

# object creation
dog1 = dog('golden retriever', 'golden')
dog2 = dog('poodle', 'white')
# calling function
print("The first dog's breed and color are:")
print(dog1.breed)
print(dog1.color)
print("The second dog's breed and color are:")
print(dog2.breed)
print(dog2.color)