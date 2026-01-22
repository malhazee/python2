class plant:
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age

if __name__ == "__main__":
    print("=== Garden Plant Registry ===")
    Plants = [
        plant("Rose", 25, 30),
        plant("Tulip", 15, 20),
        plant("Daisy", 10, 15)
    ]
    for plant in Plants:
        print(f"{plant.name}: {plant.height}cm, {plant.age} days old")
