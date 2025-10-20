class vehicle:
    def __init__(self, max_speed, mileage, name):
        self.max_speed = max_speed
        self.mileage = mileage
        self.name = name

modelX = vehicle(240, 18, "Audi")   

print("Model Max Speed:", modelX.max_speed)
print("Model Mileage:", modelX.mileage) 
print("Model Name:", modelX.name)