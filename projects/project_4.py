class User:
    id: str
    fname: str
    lname: str
    age: int

    def __init__(self, id: str, first_name: str, last_name: str, age: int):
        self.id = id
        self.fname = first_name
        self.lname = last_name
        self.age = age

    def print_name(self) -> str:
        return f"{self.fname} {self.lname}"



user1 = User("1", "John", "Smith", 30)
print(user1.print_name())