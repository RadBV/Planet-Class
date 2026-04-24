
class Planet:
    def __init__(self, name, planetType, star):
        if not all(isinstance(param, str) for param in [name, planetType, star]):
            raise TypeError("name, planet type, and star must be strings")
        
        if not all(param != "" for param in [name, planetType, star]):
            raise ValueError("name, planet type, and star must be non-empty strings")
        
        self.name = name
        self.planetType = planetType
        self.star = star
        
    def orbit(self):
        return f"{self.name} is orbiting around {self.star}..."
    
    def __str__(self):
        return f"Planet: {self.name} | Type: {self.planetType} | Star: {self.star}"
        
        

planet1 = Planet("Earth","Terrestrial","Sun")
planet2 = Planet("Jupiter","Gas Giant","Sun")
planet3 = Planet("55 Cancri e", "Super-Earth", "55 Cancri")

print(planet1)
print(planet2)
print(planet3)
print(planet1.orbit())
print(planet2.orbit())
print(planet3.orbit())