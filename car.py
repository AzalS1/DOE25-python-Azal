class Car():
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed

        def __str__(self):
            return f"brand: {self.brand}, speed: {self.speed} km/h"
         

    def acceleration(self):
        self:speed += 10
        

    def brake(self):
        if self.speed <= 0:
            return 0
        else:
            self.speed -= 10
            return self.speed

    def change_speed(car_obj, should_accelerate):
         if should_accelerate:
            new_speed = car_obj.accelerate()
        else:   
            new_speed = car_obj.brake()
        print(new_speed)
        

car1 = ("Skoda")
print(car1.speed)
car1.accelerate()
print(car1.speed)
car1.brake()
print(car1.speed)

print(car1)

car2 = ("Lamborghini", 150)
print(car2.brake())

accelerate = input("Do you want to accelerate or brake? (a/b): ")

if accelerate == "a":
    change_speed(car1, True)
else:
    change_speed(car1, False)
change_speed(car1)

car2.accelerate()
car2.brake()