class Node:
    """Single entry in the doubly linked list.

    Stores `key` alongside `value` so that when we evict the least recently
    used node from the tail, we know which key to delete from `self.cache`
    in O(1) time without scanning the dictionary.
    """
    def __init__(self, key: int = 0, value: int = 0):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:
    """Fixed-capacity cache with O(1) get and put.

    A hash map alone gives O(1) lookup but cannot track recency order.
    A doubly linked list alone tracks recency and supports O(1) reordering,
    but takes O(n) time to find a key. Combining both solves both problems.
    """
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache: dict[int, Node] = {}

        # Sentinel (dummy) bookend nodes guarantee every real node has valid
        # `prev` and `next` neighbors, eliminating None-check edge cases.
        # Most recently used sits right after `head`; least recent sits right before `tail`.
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node: Node) -> None:
        """Unlink a node by stitching its neighbors directly together."""
        prev_node = node.prev
        next_node = node.next
        prev_node.next = next_node
        next_node.prev = prev_node

    def _add_to_front(self, node: Node) -> None:
        """Place a node right after `head` to mark it as most recently used."""
        first = self.head.next
        node.prev = self.head
        node.next = first
        self.head.next = node
        first.prev = node

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1

        node = self.cache[key]
        # Accessing a key counts as "using" it, so promote it to the front.
        self._remove(node)
        self._add_to_front(node)
        return node.value

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            # Update in place rather than allocating a duplicate node.
            node = self.cache[key]
            node.value = value
            self._remove(node)
            self._add_to_front(node)
            return

        new_node = Node(key, value)
        self.cache[key] = new_node
        self._add_to_front(new_node)

        # Evict the node right before `tail` (oldest entry) once over capacity.
        if len(self.cache) > self.capacity:
            lru = self.tail.prev
            self._remove(lru)
            del self.cache[lru.key]