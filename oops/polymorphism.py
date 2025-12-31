class Laptop: # duck typing
    def build(self):
        print("Laptop build")

class Alien:
    def code(self, machine : Laptop):
        print("Alien building...")
        machine.build()

dell = Laptop()
alien = Alien()
alien.code(dell)  # Output: Alien building... Laptop build

class Desktop: # duck typing
    def build(self):
        print("Desktop build")

beast = Desktop()
alien.code(beast)  # Output: Alien building... Desktop build    

class Tablet: # does not follow duck typing
    def open_pdf(self):
        print("opening pdf")

ipad = Tablet()
# alien.code(ipad)  # This will raise an AttributeError since Tablet doesn't have build method