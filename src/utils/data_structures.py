"""Custom data structure implementations."""

from __future__ import annotations

from typing import Generic, Iterator, TypeVar

T = TypeVar("T")


class Stack(Generic[T]):
    """A simple LIFO stack."""

    def __init__(self) -> None:
        self._items: list[T] = []

    def push(self, item: T) -> None:
        self._items.append(item)

    def pop(self) -> T:
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self) -> T:
        if self.is_empty():
            raise IndexError("peek at empty stack")
        return self._items[-1]

    def is_empty(self) -> bool:
        return len(self._items) == 0

    def size(self) -> int:
        return len(self._items)

    def __iter__(self) -> Iterator[T]:
        return reversed(self._items)

    def __repr__(self) -> str:
        return f"Stack({list(reversed(self._items))})"


class Queue(Generic[T]):
    """A simple FIFO queue."""

    def __init__(self) -> None:
        self._items: list[T] = []

    def enqueue(self, item: T) -> None:
        self._items.append(item)

    def dequeue(self) -> T:
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self._items.pop(0)

    def front(self) -> T:
        if self.is_empty():
            raise IndexError("front of empty queue")
        return self._items[0]

    def is_empty(self) -> bool:
        return len(self._items) == 0

    def size(self) -> int:
        return len(self._items)

    def __iter__(self) -> Iterator[T]:
        return iter(self._items)

    def __repr__(self) -> str:
        return f"Queue({self._items})"


class LinkedListNode(Generic[T]):
    """A node in a singly-linked list."""

    def __init__(self, data: T, next_node: LinkedListNode[T] | None = None) -> None:
        self.data = data
        self.next = next_node


class LinkedList(Generic[T]):
    """A singly-linked list."""

    def __init__(self) -> None:
        self.head: LinkedListNode[T] | None = None
        self._size: int = 0

    def prepend(self, data: T) -> None:
        self.head = LinkedListNode(data, self.head)
        self._size += 1

    def append(self, data: T) -> None:
        new_node = LinkedListNode(data)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node
        self._size += 1

    def delete(self, data: T) -> bool:
        if self.head is None:
            return False
        if self.head.data == data:
            self.head = self.head.next
            self._size -= 1
            return True
        current = self.head
        while current.next is not None:
            if current.next.data == data:
                current.next = current.next.next
                self._size -= 1
                return True
            current = current.next
        return False

    def find(self, data: T) -> LinkedListNode[T] | None:
        current = self.head
        while current is not None:
            if current.data == data:
                return current
            current = current.next
        return None

    def to_list(self) -> list[T]:
        result: list[T] = []
        current = self.head
        while current is not None:
            result.append(current.data)
            current = current.next
        return result

    def size(self) -> int:
        return self._size

    def is_empty(self) -> bool:
        return self._size == 0

    def __iter__(self) -> Iterator[T]:
        current = self.head
        while current is not None:
            yield current.data
            current = current.next

    def __repr__(self) -> str:
        return f"LinkedList({self.to_list()})"
