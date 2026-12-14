class vehicle():
    def start(self):
        print("I'm vehicle")

class car(vehicle):
    
    def start(self):
        print("I'm car")
    
v = vehicle()
v.start()
ca = car()
ca.start()