class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = new_node

    def insert(self, position, data):
        if position < 1:
            print("Invalid position!")
            return
        new_node = Node(data)
        if position == 1:
            new_node.next = self.head
            self.head = new_node
            return
        current = self.head
        for _ in range(position - 2):
            if current is None:
                print("Position out of range!")
                return
            current = current.next
        if current is None:
            print("Position out of range!")
            return
        new_node.next = current.next
        current.next = new_node

    def delete(self, value):
        current = self.head
        prev = None
        while current:
            if current.data == value:
                if prev:
                    prev.next = current.next
                else:
                    self.head = current.next
                return
            prev = current
            current = current.next
        print(f"Value {value} not found.")

    def find(self, value):
        current = self.head
        position = 1
        while current:
            if current.data == value:
                return True, position
            current = current.next
            position += 1
        return False, -1

    def get_position(self, position):
        if position < 1:
            return None
        current = self.head
        for _ in range(position - 1):
            if not current:
                return None
            current = current.next
        return current.data if current else None

    # Return length of list
    def length(self):
        count = 0
        current = self.head
        while current:
            count += 1
            current = current.next
        return count

    # Reverse the linked list
    def reverse(self):
        prev = None
        current = self.head
        while current:
            nxt = current.next
            current.next = prev
            prev = current
            current = nxt
        self.head = prev

    # Convert linked list to Python list
    def to_list(self):
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result

    # Build linked list from Python list
    @classmethod
    def from_list(cls, py_list):
        ll = cls()
        for item in py_list:
            ll.append(item)
        return ll

print(" Task 1: Create List [5, 10, 15] and perform operations")
ll = SinglyLinkedList()
ll.append(5)
ll.append(10)
ll.append(15)
print("Initial list:", ll.to_list())

ll.insert(2, 7)
print("After insert 7 at position 2:", ll.to_list())

ll.delete(10)
print("After deleting 10:", ll.to_list())

found, pos = ll.find(7)
print("Find 7:", found, "at position", pos)

print("Value at position 3:", ll.get_position(3))

print("Length of list:", ll.length())

ll.reverse()
print("Reversed list:", ll.to_list())

# Task 2

print("\nTask 2: Trace operations on empty list")
ll2 = SinglyLinkedList()
ll2.append(10)
print("After append 10:", ll2.to_list())
ll2.append(20)
print("After append 20:", ll2.to_list())
ll2.insert(2, 15)
print("After insert 15 at position 2:", ll2.to_list())
ll2.delete(20)
print("After delete 20:", ll2.to_list())
ll2.append(25)
print("After append 25:", ll2.to_list())
ll2.reverse()
print("After reverse:", ll2.to_list())  


