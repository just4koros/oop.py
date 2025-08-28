## Part 1: Design Your Own Class

class Superhero:
    """
    A base class representing a superhero with core attributes and methods.
    """
    def __init__(self, name, superpower, weakness):
        """Initializes a new Superhero object."""
        self.name = name
        self.superpower = superpower
        self.weakness = weakness
        print(f"A new superhero has been created: {self.name}!")

    def introduce(self):
        """Introduces the superhero and their attributes."""
        print(f"My name is {self.name}. My power is {self.superpower}, but my weakness is {self.weakness}.")

    def use_superpower(self):
        """A method to demonstrate the use of the superpower."""
        print(f"{self.name} is using their superpower: {self.superpower}!")

# Example of creating and using an object from the base class
print("--- Base Class Example ---")
iron_man = Superhero("Iron Man", "Advanced Suit Tech", "Ego")
iron_man.introduce()
iron_man.use_superpower()

print("\n" + "="*30 + "\n")

## Part 2: Polymorphism Challenge

class FlyingHero(Superhero):
    """
    A subclass of Superhero, demonstrating inheritance and polymorphism.
    """
    def __init__(self, name, superpower, weakness, flight_speed):
        # Call the constructor of the parent class
        super().__init__(name, superpower, weakness)
        self.flight_speed = flight_speed

    def move(self):
        """Polymorphic method for a flying hero."""
        print(f"{self.name} is soaring through the sky!")
        
    def fly(self):
        """A method unique to the FlyingHero class."""
        print(f"This hero can fly at a speed of {self.flight_speed} mph!")


class GroundHero(Superhero):
    """
    Another subclass of Superhero, also demonstrating polymorphism.
    """
    def __init__(self, name, superpower, weakness, agility_level):
        # Call the constructor of the parent class
        super().__init__(name, superpower, weakness)
        self.agility_level = agility_level
    
    def move(self):
        """Polymorphic method for a ground hero."""
        print(f"{self.name} is running at top speed!")

# Create instances of the new classes
print("--- Polymorphism Demonstration ---")
superman = FlyingHero("Superman", "Flight and Super Strength", "Kryptonite", 2000)
flash = GroundHero("The Flash", "Super Speed", "Extreme Cold", "High")

# Call the `move()` method on both objects to see polymorphism in action
print("\nCalling `move()` on both objects:")
superman.move()
flash.move()

# Demonstrate other methods and attributes
print("\nMore examples:")
superman.use_superpower()
flash.introduce()