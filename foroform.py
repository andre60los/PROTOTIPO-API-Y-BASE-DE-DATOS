import random

class Pet:
    def __init__(self, name="Virtual Pet"):
        self.name = name
        self.hunger = random.randint(0, 10)  # Initial hunger level
        self.happiness = random.randint(0, 10) # Initial happiness level
        self.energy = random.randint(0, 10)   # Initial energy level

    def feed(self):
        if self.hunger > 0:
            self.hunger -= 2
            print(f"{self.name} has been fed. Hunger decreased.")
        else:
            print(f"{self.name} is not hungry right now.")

    def play(self):
        if self.energy > 0:
            self.happiness += 2
            self.energy -= 1
            print(f"{self.name} played and is happier now.")
        else:
            print(f"{self.name} is too tired to play.")

    def sleep(self):
        self.energy = 10  # Restore full energy
        print(f"{self.name} is sleeping and regaining energy.")

    def get_status(self):
        print(f"\n--- {self.name}'s Status ---")
        print(f"Hunger: {self.hunger}")
        print(f"Happiness: {self.happiness}")
        print(f"Energy: {self.energy}")
        print("-----------------------")

# Example Usage:
my_pet = Pet("Fido")

while True:
    my_pet.get_status()
    action = input("What would you like to do? (feed, play, sleep, exit): ").lower()

    if action == "feed":
        my_pet.feed()
    elif action == "play":
        my_pet.play()
    elif action == "sleep":
        my_pet.sleep()
    elif action == "exit":
        print("Goodbye!")
        break
    else:
        print("Invalid action. Please choose from 'feed', 'play', 'sleep', or 'exit'.")