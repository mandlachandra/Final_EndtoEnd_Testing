class Parent:

    def display(self):
        print("parent")

class child(Parent):

    def show(self):
        print("child")

class Grandchild(child):

    def play(self):
        print("playing")

g = Grandchild()
g.display()
g.show()
g.play()