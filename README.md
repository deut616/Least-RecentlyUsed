# LRU Cache (Java)

## Overview
A fixed-capacity Least Recently Used cache. When capacity is exceeded, the least recently accessed entry is evicted.

## Operations
- `get(key)`: returns the value if present and marks the key as most recently used; otherwise returns -1.
- `put(key, value)`: inserts or updates a key and marks it as most recently used; evicts the LRU entry if over capacity.

## Design
- `HashMap<Integer, Node>` for O(1) key lookup.
- Doubly linked list ordered from most recent (head) to least recent (tail).
- Sentinel head and tail nodes to avoid null checks on insert and remove.

## Complexity
- get: O(1)
- put: O(1)
- Space: O(capacity)

## Usage
```java
LRUCache cache = new LRUCache(2);
cache.put(1, 1);
cache.put(2, 2);
cache.get(1);    // returns 1
cache.put(3, 3); // evicts key 2
cache.get(2);    // returns -1
