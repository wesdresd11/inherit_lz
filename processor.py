#Вариант 7
from component import Component

#класс processor дочерний класс класса Component
class Processor(Component):

#конструктор, прописал все атрибуты
    def __init__(self, motherboard_model, power_unit_model,
                  power_unit_port, motherboard_soccet, motherboard_voltage_port,
                  core_count, power_consumption, processor_model, soccet):
        #применил наследование конструктора
        super().__init__(motherboard_model, power_unit_model, power_unit_port, 
                       motherboard_soccet, motherboard_voltage_port,)
        self.core_count = core_count
        self.power_consumption = power_consumption
        self.processor_model = processor_model
        self.soccet = soccet
    
#метод получения инфы о комплектущих + наследование такого же метода из класса component    
    def get_info(self):
        super().get_info()
        print(f"Количество ядер: {self.core_count}")
        print(f"Энергопотребление: {self.power_consumption}")
        print(f"Модель процессора: {self.processor_model}")
        print(f"Сокет: {self.soccet}")

#метод проверки совместимости комплектующих, проверял по совместимости из класса component
# + добавил проверку совместимости сокета процессора и сокета мат. платы, на выходе получим
# два сообщения о совместимости мат.платы с БП и о совместимости проца с мат. платой     
    def check_system_compatibility(self):      
        punit_mboard_compatibility = self.check_compatibility()
        mboard_processor_compatible = self.motherboard_soccet == self.soccet
        if mboard_processor_compatible:
            print("Система совместима")
        else:
            print("Система несовместима")
            return punit_mboard_compatibility 
