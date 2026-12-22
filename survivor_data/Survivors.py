import json

class Survivor :

    def __init__(self, path):
        with open(path) as perks :
            self.perks = json.load(perks)
        self.active = True

    def disable(self):
        self.active = False

    def enable(self):
        self.active = True

    