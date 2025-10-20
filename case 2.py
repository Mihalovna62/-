class Auto: # базовый класс
    def __init__(self, brand, model, power, fuel):  
        self.brand = str(brand)  
        self.model = str(model)
        self.power = str(power) + ' л.с.'
        self.fuel = str(fuel) + ' литров/100 км'
    
    def information(self):
        print(f'Марка: {self.brand}\nМодель: {self.model}\nМощность двигателя: {self.power}\nРасход: {self.fuel}\n')
            
class Electrocar(Auto): # производный класс, электромобили
    def __init__(self, brand, model, power, fuel):  
        super().__init__(brand, model, power, fuel)  
        self.fuel = str(fuel) + ' кВт/ч' # отсутствует ДВС --> измеряем в киловаттах на час
    
    def information(self):
        print(f'Марка: {self.brand}\nМодель: {self.model}\nМощность двигателя: {self.power}\nРасход: {self.fuel}\n')

# Тест базового класса
a = Auto('Toyota', 'Camry XV50', '145', 11)
a.information()

# Тест проивзодного класса
b = Electrocar('BMW', 'iX3 (G08)', '145', 25)
b.information()