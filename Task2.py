class animal:
    def __init__(self, sound):
        self.sound = sound

    def make_sound(self):
        print(self.sound)

dog = animal('wof wof')
dog.make_sound()