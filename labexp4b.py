class Node:
    def __init__(self, val):
        self.value = val
        self.next = None


class CSLL:
    def __init__(self):
        self.head = None

    def add(self, val):
        if self.empty() is True:
            self.head = Node(val)
            self.head.next = self.head
            print("Head value created")
            return

        opt = int(input(
            "Enter 1 to add a Node at the beginning\n"
            "Enter 2 to add a Node at the end\n"
            "Enter 3 to add a Node in the middle:"
        ))

        if opt == 1:
            a = Node(val)
            a.next = self.head
            n = self.head

            while n.next is not self.head:
                n = n.next

            n.next = a
            self.head = a

        elif opt == 2:
            i = self.head

            while i.next is not self.head:
                i = i.next

            i.next = Node(val)
            i.next.next = self.head

        elif opt == 3:
            pos = int(input("Enter the position: "))
            n = self.head
            f = self.head
            flag = 0
            i = 1

            while f.next is not self.head:
                if i == pos:
                    flag = 1
                    break

                i += 1
                n = n.next
                f = f.next

            if flag == 1:
                n.next = Node(val)
                n.next.next = f
            else:
                print("Position not found")

    def delete(self):
        if self.empty() is True:
            print("Linked List empty")
            return

        print("THE LINKED LIST")
        print(self.head.value, "<== HEAD")

        n = self.head.next

        while n is not self.head:
            print(n.value)
            n = n.next

        print("Linked List ends")


obj = CSLL()

while True:
    option = int(input(
        "Enter 1 to add an element\n"
        "Enter 2 to delete an element\n"
        "Enter 3 to clear the Linked List\n"
        "Enter 4 to display the Linked List\n"
        "Enter 5 to exit:"
    ))

    if option == 1:
        value = int(input("Enter the value you want to add: "))
        obj.add(value)
        continue

    elif option == 2:
        obj.delete()
        continue

    elif option == 3:
        obj.clear()
        continue

    elif option == 4:
        obj.display()
        continue

    elif option == 5:
        print("Goodbye")
        break

    else:
        print("Wrong option") 
