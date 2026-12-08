class Node:
    def __init__(self, key: int = None, val: int = None, next = None, prev = None):
        self.key = key
        self.val = val
        self.next = next
        self.prev = prev

class LRUCache:
    # What data structure for the cache? Array? Stack? Queue? Maybe a combo?
    # Least recently used sounds like FIFO
    # key/value sounds like hashmap

    # to make get and put O(1), we cant iterate through a list, so we need to keep the recency as part of the hashmap
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.head = Node() #LRU side
        self.tail = Node() #MRU side
        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self.remove(node)
        self.insert(node)
        return node.val


    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
        
        node = Node(key,value)
        self.cache[key] = node
        self.insert(node)

        if len(self.cache) > self.capacity:
            lru = self.head.next
            self.remove(lru)
            del self.cache[lru.key]

    def remove(self, node)->None:
        node.next.prev = node.prev
        node.prev.next = node.next


    def insert(self, node)->None:
        prev = self.tail.prev

        prev.next = node
        node.prev = prev

        node.next = self.tail
        self.tail.prev = node