#Вариант 7 
#создал класс
class Component:

#конструктор, задал необходимые атрибуты
    def __init__(self, motherboard_model, power_unit_model,
                  power_unit_port, motherboard_soccet, motherboard_voltage_port):
        self.motherboard_model = motherboard_model #Модель материнской платы
        self.power_unit_model = power_unit_model #Модель блока питания
        self.power_unit_port = power_unit_port #Тип порта БП
        self.motherboard_soccet = motherboard_soccet #Сокет материнской платы
        self.motherboard_voltage_port = motherboard_voltage_port #Порт питания материнской платы

#метод получения информации а комплектующих    
    def get_info(self):
        print(f"Модель материнской платы: {self.motherboard_model}")
        print(f"Модель блока питания: {self.power_unit_model}")
        print(f"Тип порта БП: {self.power_unit_port}")
        print(f"Сокет материнской платы: {self.motherboard_soccet}")
        print(f"Порт питания материнской платы: {self.motherboard_voltage_port}")

#метод проверки совместимости, проверяем по типу порта бп и порту питания мат. платы, если значения одинаковы
#то комплектующие совместимы и мы получим об этом сообщение    
    def check_compatibility(self):
        compatible = self.power_unit_port == self.motherboard_voltage_port
        if compatible:
            print(f"{self.motherboard_model} совместима с {self.power_unit_model}")
        else:
            print(f"{self.motherboard_model} не совместима с {self.power_unit_model}")

    


