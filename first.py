class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def insert(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node

    def delete_from_beginning(self):
        if not self.head:
            print("List is empty!")
            return
        self.head = self.head.next
        print("Deleted from beginning.")

    def delete_from_end(self):
        if not self.head:
            print("List is empty!")
            return
        if not self.head.next:
            self.head = None
        else:
            temp = self.head
            while temp.next.next:
                temp = temp.next
            temp.next = None
        print("Deleted from end.")

    def display(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")

ll = LinkedList()
for i in [10, 20, 30, 40]:
    ll.insert(i)

print("Original List:")
ll.display()

ll.delete_from_beginning()
print("After deleting from beginning:")
ll.display()

ll.delete_from_end()
print("After deleting from end:")
ll.display()
