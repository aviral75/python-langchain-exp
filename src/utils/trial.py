class Node:
    value: str
    next: 'Node' = None # type: ignore  # Forward reference
    prev: 'Node' = None # type: ignore  # Backward reference
   
    def __init__(self, value: str):
        self.value = value
        
    def __repr__(self):
        return f"Node({self.value})"  
    
    def insert_after(self, new_node: 'Node'):
        new_node.prev = self
        new_node.next = self.next
        if self.next:
            self.next.prev = new_node
        self.next = new_node

    def insert_before(self, new_node: 'Node'):
        new_node.next = self
        new_node.prev = self.prev
        if self.prev:
            self.prev.next = new_node
        self.prev = new_node
    
    def delete(self):
        if self.prev:
            self.prev.next = self.next
        if self.next:
            self.next.prev = self.prev
        self.prev = None
        self.next = None

class DoublyLinkedList:
    head: Node = None # type: ignore
    tail: Node = None # type: ignore
    
    def __init__(self):
        self.head = None
        self.tail = None
        
    def __repr__(self):
        nodes = []
        current = self.head
        while current:
            nodes.append(repr(current))
            current = current.next
        return " <-> ".join(nodes)
    
    def add_to_head(self, value: str):
        new_node = Node(value)
        if not self.head:
            self.head = new_node
            self.tail = new_node
        else:
            self.head.insert_before(new_node)
            self.head = new_node
    
    def add_to_tail(self, value: str):
        new_node = Node(value)
        if not self.tail:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.insert_after(new_node)
            self.tail = new_node
    
    def remove_from_head(self):
        if not self.head:
            return None
        removed_value = self.head.value
        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.head = self.head.next
            if self.head:
                self.head.prev.delete()
        return removed_value
    
    def remove_from_tail(self):
        if not self.tail:
            return None
        removed_value = self.tail.value
        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.tail = self.tail.prev
            if self.tail:
                self.tail.next.delete()
        return removed_value
    
    def move_to_front(self, node: Node):
        if node == self.head:
            return
        if node == self.tail:
            self.tail = node.prev
            if self.tail:
                self.tail.next = None
        node.delete()
        node.prev = None
        node.next = self.head
        if self.head:
            self.head.prev = node
        self.head = node
        if not self.tail:
            self.tail = node
    
    def move_to_end(self, node: Node):
        if node == self.tail:
            return
        if node == self.head:
            self.head = node.next
            if self.head:
                self.head.prev = None
        node.delete()
        node.next = None
        node.prev = self.tail
        if self.tail:
            self.tail.next = node
        self.tail = node
        if not self.head:
            self.head = node    
    
    def delete(self, node: Node):
        if not node:
            return
        if node == self.head:
            self.remove_from_head()
        elif node == self.tail:
            self.remove_from_tail()
        else:
            node.delete()

# Example usage:
if __name__ == "__main__":
    dll = DoublyLinkedList()
    dll.add_to_head("A")
    dll.add_to_tail("B")
    dll.add_to_tail("C")
    print(dll)  # Node(A) <-> Node(B) <-> Node(C)
    
    dll.move_to_front(dll.tail)  # Move C to front
    print(dll)  # Node(C) <-> Node(A) <-> Node(B)
    
    dll.remove_from_head()  # Remove C
    print(dll)  # Node(A) <-> Node(B)
    
    dll.remove_from_tail()  # Remove B
    print(dll)  # Node(A)