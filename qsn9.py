class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
class Address:
    def __init__(self, street, city, zipcode):
        self.street = street
        self.city = city
        self.zipcode = zipcode
class Contact:
    def __init__(self, person, address):
        self.person = person
        self.address = address
    def display_contact(self):
        print(f"Name: {self.person.name}")
        print(f"Age: {self.person.age}")
        print(f"Street: {self.address.street}")
        print(f"City: {self.address.city}")
        print(f"Zipcode: {self.address.zipcode}")
person1 = Person("Crystal Khanal", 20)
address1 = Address("123 Maple St", "New York", "10001")
contact1 = Contact(person1, address1)
contact1.display_contact()
