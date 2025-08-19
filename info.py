class Node:
    def __init__(self, id, name, age, next):
        self.id = id
        self.name = name
        self.age = age
        self.next = next
class LinkedList:
    def __init__(self, head = None):
        self.head = None
    def printinfo(self):
        if self.head == None:
            print("The list of students information is empty :|")
        else:
            n = self.head
            while True:
                print("{id = " + str(n.id), ", name = " + str(n.name), ", age = " + str(n.age) + "}")
                if n.next is None:
                    break
                n = n.next
    def addinfo(self, id, name, age):
        if self.head == None:
            self.head = Node(id, name, age, None)
        else:
            cn = self.head
            while cn.next != None:
                cn = cn.next
            cn.next = Node(id, name, age, None)
        print("{id = " + str(id), ", name = " + str(name), ", age = " + str(age) + "}")
    def search(self, id):
        n = self.head
        while True:
            if n.id == id:
                print("The information of student was found :)")
                print("{id = " + str(n.id), ", name = " + str(n.name), ", age = " + str(n.age) + "}")
                break
            if n.next == None:
                print("The information of student wasn't found :(")
                break
            n = n.next
    def deleteinfo(self, id):
        if self.head == None:
            print("The list is empty :|")
            return
        if self.head.id == id:
            self.head = self.head.next
        else:
            c = self.head
            while True:
                if c.next == None:
                    break
                if c.next.id == id:
                    c.next = c.next.next
                    break
                c = c.next
ob2 = LinkedList()
print("1) print items")
print("2) add items")
print("3) search items")
print("4) delete items")
print("5) exit")
a = int(input("Enter your choice from this list ( 1) print items, 2) add items, 3) search items, 4) delete items, 5) exit ): "))
if a == 1:
    ob2.printinfo()
elif a == 2:
    id = int(input("please enter id of student: "))
    name = input("please enter name of student: ")
    age = int(input("please enter age of student: "))
    ob2.addinfo(id, name, age)
elif a == 3:
    id = int(input("please enter id of student you want to search: "))
    ob2.search(id)
elif a == 4:
    id = int(input("please enter id of student you want to delete: "))
    ob2.deleteinfo(id)
elif a == 5:
    exit()
else:
    print("invalid input :|")
while a != 5:
    print("1) print items")
    print("2) add items")
    print("3) search item")
    print("4) delete item")
    print("5) exit")
    a = int(input("Enter your choice from this list ( 1) print items, 2) add items, 3) search items, 4) delete items, 5) exit ): "))
    if a == 1:
        ob2.printinfo()
    elif a == 2:
        id = int(input("please enter id of student: "))
        name = input("please enter name of student: ")
        age = int(input("please enter age of student: "))
        ob2.addinfo(id, name, age)
    elif a == 3:
        id = int(input("please enter id of student you eant to search: "))
        ob2.search(id)
    elif a == 4:
        id = int(input("please enter id of student you want to delete: "))
        ob2.deleteinfo(id)
    elif a == 5:
        exit()
    else:
        print("invalid input :|")