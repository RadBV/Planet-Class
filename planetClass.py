
class Planet:
    def __init__(self, name, planetType, star):
        if not all(isinstance(param, str) for param in [name, planetType, star]):
            raise TypeError("name, planet type, and star must be strings")
        
        if not all(param != "" for param in [name, planetType, star]):
            raise ValueError("name, planet_type, and star must be non-empty strings")
        
        self.name = name
        self.planetType = planetType
        self.star = star
        
    def orbit(self):
        return f"{self.name} is orbiting around {self.star}..."
        
        

planet = Planet("Earth","Terrestrial","Sun")
print(planet.orbit())