class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"name: {self.name}, age: {self.age}"

    def greet(self, name_to_greet=None):
        if name_to_greet:
            print(f"Hello {name_to_greet}, my name is {self.name} and I am {self.age} years old.")
        else:
            print(f"Hello, my name is {self.name} and I am {self.age} years old.")

    def change_name(self, new_name):
        self.name = new_name

    def get_name(self):
        return self.name


def demo():
    p1 = Person("Calle", 31)
    p2 = Person("Anna", 28)
    p3 = Person("Bertil", 25)
    p4 = Person("David", 22)
    p1.greet()
    p2.greet("Adam")
    p3.greet("Eva")
    p4.greet()

    person_list = [p1, p2, p3, p4]
    # range(x) = intervallet 0 upp till x
    for i in range(len(person_list)):
        print(f"person #{i+1}: {person_list[i]}")

    for p in person_list:
        print(p)

    print(f"{p1.name} is {p1.age} years old.")

    # change name interactively (only when run in a terminal)
    try:
        new_name = input(f"Enter a new name for {p1.name}: ")
    except EOFError:
        # when input is not available (e.g., automated run), skip it
        new_name = None

    if new_name:
        p1.change_name(new_name)
        print("new name is", p1.get_name())


if __name__ == "__main__":
    demo()