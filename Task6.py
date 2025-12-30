class car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
    def __str__(self):
        return f'car brand = {self.brand}, car = model {self.model}, car year = {self.year}'
    def __repr__(self):
        return f'car brand = {self.brand!r}, car = model {self.model!r}, car year = {self.year!r}'

car1 = car('BMW', 'Mathematics', 1999)
print(str(car1))
print(repr(car1))