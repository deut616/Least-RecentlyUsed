# LRU Cache (Python)

## Overview
A fixed-capacity Least Recently Used (LRU) cache implemented in Python. When capacity is exceeded, the least recently accessed entry is evicted.

## Operations
- `get(key)`: returns the value if present and marks the key as most recently used; otherwise returns `-1`.
- `put(key, value)`: inserts or updates a key and marks it as most recently used; evicts the LRU entry if over capacity.

## Design
- Python `dict` (`dict[int, Node]`) for O(1) average key lookup.
- Doubly linked list ordered from most recent (head) to least recent (tail).
- Sentinel head and tail nodes to avoid `None` checks on insert and remove.

## Complexity
- `get`: O(1) average
- `put`: O(1) average
- Space: O(capacity)

## Usage
```python
from lru_cache import LRUCache

cache = LRUCache(2)
cache.put(1, 1)
cache.put(2, 2)
cache.get(1)    # returns 1
cache.put(3, 3) # evicts key 2
cache.get(2)    # returns -1
