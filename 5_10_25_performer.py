class Singer:
    def sing(self):
        print("Singing a song")

class Dancer:
    def dance(self):
        print("Dancing to the beat")

class Performer(Singer, Dancer):
    def perform(self):
        self.sing()
        self.dance()

performer_1 = Performer()
performer_1.perform()
