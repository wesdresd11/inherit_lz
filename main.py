#Вариант 7
from processor import Processor

def main():
    computer = Processor(
        motherboard_model = input('Модель материнской платы:'),
        power_unit_model = input('Модель БП:'),
        power_unit_port = input('Порт БП:'),
        motherboard_soccet = input('Сокет мат.платы:'),
        motherboard_voltage_port = input('Порт напряжения мат.платы:'),
        core_count = int(input('Число ядер:')),
        power_consumption = int(input('Энергопотребление:')),
        processor_model = input('Модель процессора:'),
        soccet = input('Сокет:'))

    computer.get_info()
    computer.check_system_compatibility()

if __name__ == "__main__":
    main()