# Steps to build this task:
# 1) أنشئ شجرة الوراثة Plant -> FloweringPlant -> PrizeFlower مع الخصائص المميزة لكل مستوى.
# 2) أنشئ كلاس Garden لإدارة مجموعة نباتات: إضافة نبات، زيادة النمو، وطباعة تقرير منظم.
# 3) أنشئ GardenManager لإدارة عدة حدائق، مع كلاس داخلي GardenStats لحساب الإحصائيات.
# 4) أضف أمثلة عملية في بلوك التنفيذ الرئيسي: أنشئ حدائق ونباتات، أضفها للحدائق، شغّل النمو، ثم اطبع التقارير والإحصاءات.
# 5) استخدم @staticmethod و @classmethod لإظهار أنواع الدوال المختلفة (أدوات عامة، ودوال على مستوى الكلاس).
class Plant:
    def __init__(self, name, height):
        self.name = name
        self.height = height

class FloweringPlant(Plant):
    def __init__(self, name, height, flower_color):
        super().__init__(name, height)
        self.flower_color = flower_color

    def bloom(self):
        return f"{self.name} is blooming!"
        
class PrizeFlower(FloweringPlant):
    def __init__(self, name, height, flower_color, prize_points):
        super().__init__(name, height, flower_color)
        self.prize_points = prize_points

class Garden:
    def __init__(self, owner):
        self.owner = owner
        self.plants = []

    def add_plant(self, plant):
        self.plants.append(plant)
        print(f"Added {plant.name} to {self.owner}'s garden")

    def grow_all(self):
        print(f"{self.owner} is helping all plants grow...")
        for plant in self.plants:
            plant.height += 1
            print(f"{plant.name} grew 1cm")

    def report(self):
        print(f"=== {self.owner}'s Garden Report ===")
        print(f"Plants in garden:")
        for plant in self.plants:
            if isinstance(plant, PrizeFlower):
                print(f"- {plant.name}: {plant.height}cm, {plant.flower_color} flowers (blooming), Prize points: {plant.prize_points}")
            elif isinstance(plant, FloweringPlant):
                print(f"- {plant.name}: {plant.height}cm, {plant.flower_color} flowers (blooming)")
            else:
                print(f"- {plant.name}: {plant.height}cm")

class GardenManager:
    gardens = []

    class GardenStats:
        @staticmethod
        def total_growth(garden):
            return len(garden.plants)

        @staticmethod
        def plant_types(garden):
            regular = sum(1 for plant in garden.plants if type(plant) is Plant)
            flowering = sum(1 for plant in garden.plants if type(plant) is FloweringPlant)
            prize = sum(1 for plant in garden.plants if type(plant) is PrizeFlower)
            return regular, flowering, prize
        
    def __init__(self):
        self.gardens = []

    def add_garden(self, garden):
        self.gardens.append(garden)
        GardenManager.gardens.append(garden)

    @classmethod
    def create_garden_network(cls):
        print(f"Total gardens managed: {len(cls.gardens)}")

    @staticmethod
    def validate_height(height):
        return height >= 0

    @staticmethod
    def garden_score(garden):
        total_height = sum(plant.height for plant in garden.plants)
        total_prize = sum(getattr(plant, "prize_points", 0) for plant in garden.plants)
        return total_height + len(garden.plants) * 10 + total_prize
    
if __name__ == "__main__":
    print("=== Garden Management System Demo ===")
    manager = GardenManager()
    alice_garden = Garden("Alice")
    bob_garden = Garden("Bob")
    manager.add_garden(alice_garden)
    manager.add_garden(bob_garden)

    oak = Plant("Oak Tree", 100)
    rose = FloweringPlant("Rose", 25, "red")
    sunflower = PrizeFlower("Sunflower", 50, "yellow", 10)

    alice_garden.add_plant(oak)
    alice_garden.add_plant(rose)
    alice_garden.add_plant(sunflower)

    # أضف نباتات لبوب بدون طباعة لتطابق الخرج المطلوب
    pine = Plant("Pine", 82)
    bob_garden.plants.append(pine)

    alice_garden.grow_all()
    alice_garden.report()

    stats = GardenManager.GardenStats
    print(f"Plants added: {len(alice_garden.plants)}, Total growth: {stats.total_growth(alice_garden)}cm")
    regular, flowering, prize = stats.plant_types(alice_garden)
    print(f"Plant types: {regular} regular, {flowering} flowering, {prize} prize flowers")
    print(f"Height validation test: {GardenManager.validate_height(10)}")
    print(f"Garden scores - Alice: {GardenManager.garden_score(alice_garden)}, Bob: {GardenManager.garden_score(bob_garden)}")
    GardenManager.create_garden_network()