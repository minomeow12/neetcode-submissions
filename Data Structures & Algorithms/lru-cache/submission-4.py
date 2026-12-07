class ListNode:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None
    
class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.lru = {}
        self.head = ListNode(-1,-1)
        self.tail = ListNode(-1,-1)
        self.head.next = self.tail
        self.tail.prev = self.head

    #{1,10. 2=29}    

    def remove_node(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev
    
    def insert_node(self, node):
        #if no node insert:
        if self.head.next == self.tail.prev:
            self.head.next = node
            node.prev = self.head
            node.next = self.tail
            self.tail.prev = node
        else:
            last = self.tail.prev
            last.next = node
            node.prev = last
            node.next = self.tail
            self.tail.prev = node


    def get(self, key: int) -> int:
        if key not in self.lru:
            return -1
        else:
            node = self.lru[key]
            #remove the node
            self.remove_node(node)
            #insert the node at the end
            self.insert_node(node)
            return node.value

        

    def put(self, key: int, value: int) -> None:
        if key in self.lru:
            node = self.lru[key]
            self.remove_node(node)
            
            self.insert_node(node)
            node.value = value

        else:
            if len(self.lru) == self.capacity:
                #remove node
                lru_n = self.head.next
                self.remove_node(lru_n)
                #remove node out of map
                del self.lru[lru_n.key]

            #insert node
            node = ListNode(key,value)
            self.insert_node(node)
            #insert key
            self.lru[key] = node

        
