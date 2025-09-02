class clothes:
    color = "red"#this is an attribute
    size = "M"
def wear(jacket):#this is a method
    print("Wearing clothes")


def __init__(jacket, color, size):#this is a constructor
    jacket.color = color
    jacket.size = size
#inheritance
class wear:
    def __init__(self, color, size):
        self.color = color
        self.size = size

class clothes(wear):
    pass
clothes=clothes("blue","L")
print(clothes.color)
print(clothes.size)


#activity two
class vehicle:
    def move(self):
        pass
class car(vehicle):
        def move(self):
            print("The car is moving")
class plane(vehicle):
        def move(self):
            print("The plane is flying")
class boat(vehicle):
        def move(self):
            print("The boat is sailing")
c=car()
p=plane()
b=boat()
c.move()
p.move()
b.move()
                  