# -------------------------------
# 🎮 Game Character System
# -------------------------------
def run_game_character_system():
    class Character:
        def __init__(self, name, health):
            self.name = name
            self.health = health
        def attack(self):
            print(f"{self.name} attacks!")

    class Warrior(Character):
        def __init__(self, name, health):
            super().__init__(name, health)
        def attack(self):
            print(f"{self.name} swings a sword!")

    class Mage(Character):
        def __init__(self, name, health):
            super().__init__(name, health)
        def attack(self):
            print(f"{self.name} casts a magic spell!")

    class Archer(Character):
        def __init__(self, name, health):
            super().__init__(name, health)
        def attack(self):
            print(f"{self.name} shoots an arrow!")

    characters = [Warrior("Thor", 100), Mage("Merlin", 80), Archer("Robin", 90)]
    for character in characters:
        character.attack()


# -------------------------------
# 🤖 Smart Home System
# -------------------------------
def run_smart_home_system():
    class Device:
        def turn_on(self):
            print("Device turned on")

    class Light(Device):
        def turn_on(self):
            print("Light turned on")

    class Speaker(Device):
        def turn_on(self):
            print("Speaker started")

    class SecurityCamera(Device):
        def __init__(self):
            self.__recording = False
        def turn_on(self):
            self.__recording = True
            print("Camera recording")
        def is_recording(self):
            return self.__recording

    class SmartHome:
        def __init__(self, devices):
            self.devices = devices
        def turn_everything_on(self):
            for device in self.devices:
                device.turn_on()

    devices = [Light(), Speaker(), SecurityCamera()]
    home = SmartHome(devices)
    home.turn_everything_on()


# -------------------------------
# 🚀 Space Mission System
# -------------------------------
def run_space_mission_system():
    class Spacecraft:
        def __init__(self, name, fuel):
            self.name = name
            self.__fuel = fuel
        def get_fuel(self):
            return self.__fuel
        def set_fuel(self, fuel):
            if fuel >= 0:
                self.__fuel = fuel
        def travel(self):
            print(f"{self.name} is traveling with {self.__fuel} fuel.")

    class CargoShip(Spacecraft):
        def __init__(self, name, fuel, cargo_weight):
            super().__init__(name, fuel)
            self.cargo_weight = cargo_weight
        def travel(self):
            print(f"{self.name} carries {self.cargo_weight} tons of cargo with {self.get_fuel()} fuel.")

    class ResearchShip(Spacecraft):
        def __init__(self, name, fuel, research_equipment):
            super().__init__(name, fuel)
            self.research_equipment = research_equipment
        def travel(self):
            print(f"{self.name} conducts research with {self.research_equipment} using {self.get_fuel()} fuel.")

    ships = [CargoShip("CargoX", 500, 200), ResearchShip("Explorer", 300, "Lab Kit")]
    for ship in ships:
        ship.travel()


# -------------------------------
# 🕵️ Secret Agent System
# -------------------------------
def run_secret_agent_system():
    from abc import ABC, abstractmethod

    class Agent(ABC):
        def __init__(self, name, agent_id, salary):
            self.name = name
            self.agent_id = agent_id
            self.__salary = salary
        def get_salary(self):
            return self.__salary
        @abstractmethod
        def mission(self):
            pass

    class FieldAgent(Agent):
        def mission(self):
            print(f"Agent {self.name} ({self.agent_id}) is completing a field mission.")

    class CyberAgent(Agent):
        def mission(self):
            print(f"Agent {self.name} ({self.agent_id}) is hacking into the system.")

    agents = [FieldAgent("James", "007", 100000), CyberAgent("Natasha", "CYB123", 120000)]
    for agent in agents:
        agent.mission()


# -------------------------------
# 🏪 Virtual Mall System
# -------------------------------
def run_virtual_mall_system():
    class Shop:
        def __init__(self, shop_name, owner):
            self.shop_name = shop_name
            self.owner = owner
            self.__revenue = 0
        def add_revenue(self, amount):
            if amount > 0:
                self.__revenue += amount
        def get_revenue(self):
            return self.__revenue
        def sell(self):
            print(f"{self.shop_name} owned by {self.owner} is selling something.")

    class ClothingShop(Shop):
        def __init__(self, shop_name, owner):
            super().__init__(shop_name, owner)
        def sell(self):
            self.add_revenue(500)
            print(f"{self.shop_name} sells clothes. Revenue: {self.get_revenue()}")

    class FoodShop(Shop):
        def __init__(self, shop_name, owner):
            super().__init__(shop_name, owner)
        def sell(self):
            self.add_revenue(300)
            print(f"{self.shop_name} sells food. Revenue: {self.get_revenue()}")

    class ElectronicsShop(Shop):
        def __init__(self, shop_name, owner):
            super().__init__(shop_name, owner)
        def sell(self):
            self.add_revenue(1000)
            print(f"{self.shop_name} sells electronics. Revenue: {self.get_revenue()}")

    shops = [ClothingShop("Fashion Hub", "Alice"), FoodShop("Tasty Treats", "Bob"), ElectronicsShop("Tech World", "Charlie")]
    for shop in shops:
        shop.sell()


# -------------------------------
# Main Menu
# -------------------------------
if __name__ == "__main__":
    print("Choose a project to run:")
    print("1. Game Character System")
    print("2. Smart Home System")
    print("3. Space Mission System")
    print("4. Secret Agent System")
    print("5. Virtual Mall System")

    choice = input("Enter choice (1-5): ")

    if choice == "1":
        run_game_character_system()
    elif choice == "2":
        run_smart_home_system()
    elif choice == "3":
        run_space_mission_system()
    elif choice == "4":
        run_secret_agent_system()
    elif choice == "5":
        run_virtual_mall_system()
    else:
        print("Invalid choice!")
