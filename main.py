# ===============================================Task_1=====================================================

class Vehicle:
    def __init__(self, name , mileage):
        self._name = name
        self._mileage = mileage

    def get_vehicle_type(self,number_of_wheels, ):
        if number_of_wheels == 2:
            return f"Это мотоцикл марки {self._name}"
        elif number_of_wheels == 3:
            return f"Это трицикл марки {self._name}"
        elif number_of_wheels == 4:
            return f"Это автомобиль марки {self._name}"
        else:
            return f"я не знаю таких ТС"

    def get_vehicle_advice(self):
        if self._mileage <= 50000:
            return f"Неплохо, {self._name} можно брать"
        elif self._mileage in range(50001,100000):
            return f"{self._name} надо внимательно проверить."
        elif self._mileage in range(100001,150000):
            return f"{self._name} надо провести полную диагностику"
        else:
            return f"{self._name} лучше не покупать"


if __name__=="__main__":

    vehicle = Vehicle("BMW", 50000)
    vehicle1 = Vehicle("Audi", 30000)
    vehicle2 = Vehicle("Жигуар(Ваз2106)", 300000)
    vehicle3 = Vehicle("Suzuki", 15000)
    vehicle4 = Vehicle("Test", 1000)
    vehicle5 = Vehicle("Honda", 12000)

    print("=== Тип ТС ===")
    print(vehicle.get_vehicle_type(2))
    print(vehicle1.get_vehicle_type(4))
    print(vehicle2.get_vehicle_type(4))
    print(vehicle3.get_vehicle_type(4))
    print(vehicle4.get_vehicle_type(1))
    print(vehicle5.get_vehicle_type(3))
    print()
    print("=== Покупать или нет ===")
    print(vehicle.get_vehicle_advice())
    print(vehicle1.get_vehicle_advice())
    print(vehicle2.get_vehicle_advice())
    print(vehicle3.get_vehicle_advice())
    print(vehicle4.get_vehicle_advice())
    print(vehicle5.get_vehicle_advice())


# ===============================================Task_2=====================================================

# class Guitar:
#
#     def __init__(self, brand, model, sound_type, strings_count=6):
#         self.brand = brand
#         self.model = model
#         self.sound_type = sound_type
#         self.strings_count = strings_count
#         self.is_tuned = False
#
#     def tune(self):
#         # Настроить гитару
#         self.is_tuned = True
#         return f"{self.brand} {self.model} настроена"
#
#     def play_chord(self, chord):
#         # Играть аккорд
#         if not self.is_tuned:
#             return  "Гитара не настроена! Сначала настройте её"
#         else:
#             return f"Играю аккорд {chord} на {self.sound_type} гитаре {self.brand} {self.model}"
#
#     def chord_info(self,chord):
#         return f"Аккорд {chord}"
#
# electric_guitar = Guitar("Ibanez", "Stratocaster", "Электро")
#
# acoustic_guitar = Guitar("Yamaha","F310", "Акустика", 6)
#
# print("Электрогитара")
# print(electric_guitar.tune())
# print(electric_guitar.play_chord("C"))
# print(electric_guitar.chord_info("C - До-мажор"))
# print()
# print("Акустическая гитара")
# print(acoustic_guitar.tune())
# print(acoustic_guitar.play_chord("Am"))
# print(acoustic_guitar.chord_info("Am - Ля-минор"))
