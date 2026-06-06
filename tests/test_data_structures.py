"""Comprehensive tests for data_structures module."""

import pytest

from src.utils.data_structures import LinkedList, Queue, Stack


class TestStack:
    def test_push_and_pop(self):
        s: Stack[int] = Stack()
        s.push(1)
        s.push(2)
        s.push(3)
        assert s.pop() == 3
        assert s.pop() == 2
        assert s.pop() == 1

    def test_peek(self):
        s: Stack[str] = Stack()
        s.push("a")
        s.push("b")
        assert s.peek() == "b"
        assert s.size() == 2

    def test_is_empty(self):
        s: Stack[int] = Stack()
        assert s.is_empty() is True
        s.push(42)
        assert s.is_empty() is False

    def test_size(self):
        s: Stack[int] = Stack()
        assert s.size() == 0
        s.push(1)
        s.push(2)
        assert s.size() == 2
        s.pop()
        assert s.size() == 1

    def test_pop_empty_raises(self):
        s: Stack[int] = Stack()
        with pytest.raises(IndexError, match="pop from empty stack"):
            s.pop()

    def test_peek_empty_raises(self):
        s: Stack[int] = Stack()
        with pytest.raises(IndexError, match="peek at empty stack"):
            s.peek()

    def test_iter(self):
        s: Stack[int] = Stack()
        s.push(1)
        s.push(2)
        s.push(3)
        assert list(s) == [3, 2, 1]

    def test_repr(self):
        s: Stack[int] = Stack()
        s.push(1)
        s.push(2)
        assert repr(s) == "Stack([2, 1])"


class TestQueue:
    def test_enqueue_and_dequeue(self):
        q: Queue[int] = Queue()
        q.enqueue(1)
        q.enqueue(2)
        q.enqueue(3)
        assert q.dequeue() == 1
        assert q.dequeue() == 2
        assert q.dequeue() == 3

    def test_front(self):
        q: Queue[str] = Queue()
        q.enqueue("x")
        q.enqueue("y")
        assert q.front() == "x"
        assert q.size() == 2

    def test_is_empty(self):
        q: Queue[int] = Queue()
        assert q.is_empty() is True
        q.enqueue(1)
        assert q.is_empty() is False

    def test_size(self):
        q: Queue[int] = Queue()
        assert q.size() == 0
        q.enqueue(10)
        q.enqueue(20)
        assert q.size() == 2
        q.dequeue()
        assert q.size() == 1

    def test_dequeue_empty_raises(self):
        q: Queue[int] = Queue()
        with pytest.raises(IndexError, match="dequeue from empty queue"):
            q.dequeue()

    def test_front_empty_raises(self):
        q: Queue[int] = Queue()
        with pytest.raises(IndexError, match="front of empty queue"):
            q.front()

    def test_iter(self):
        q: Queue[int] = Queue()
        q.enqueue(1)
        q.enqueue(2)
        q.enqueue(3)
        assert list(q) == [1, 2, 3]

    def test_repr(self):
        q: Queue[int] = Queue()
        q.enqueue(1)
        q.enqueue(2)
        assert repr(q) == "Queue([1, 2])"


class TestLinkedList:
    def test_prepend(self):
        ll: LinkedList[int] = LinkedList()
        ll.prepend(3)
        ll.prepend(2)
        ll.prepend(1)
        assert ll.to_list() == [1, 2, 3]

    def test_append(self):
        ll: LinkedList[int] = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.to_list() == [1, 2, 3]

    def test_append_to_empty(self):
        ll: LinkedList[str] = LinkedList()
        ll.append("only")
        assert ll.to_list() == ["only"]

    def test_delete_head(self):
        ll: LinkedList[int] = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.delete(1) is True
        assert ll.to_list() == [2, 3]

    def test_delete_middle(self):
        ll: LinkedList[int] = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.delete(2) is True
        assert ll.to_list() == [1, 3]

    def test_delete_tail(self):
        ll: LinkedList[int] = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.delete(3) is True
        assert ll.to_list() == [1, 2]

    def test_delete_not_found(self):
        ll: LinkedList[int] = LinkedList()
        ll.append(1)
        assert ll.delete(99) is False

    def test_delete_from_empty(self):
        ll: LinkedList[int] = LinkedList()
        assert ll.delete(1) is False

    def test_find_existing(self):
        ll: LinkedList[int] = LinkedList()
        ll.append(10)
        ll.append(20)
        node = ll.find(20)
        assert node is not None
        assert node.data == 20

    def test_find_missing(self):
        ll: LinkedList[int] = LinkedList()
        ll.append(10)
        assert ll.find(99) is None

    def test_size(self):
        ll: LinkedList[int] = LinkedList()
        assert ll.size() == 0
        ll.append(1)
        ll.append(2)
        assert ll.size() == 2
        ll.delete(1)
        assert ll.size() == 1

    def test_is_empty(self):
        ll: LinkedList[int] = LinkedList()
        assert ll.is_empty() is True
        ll.append(1)
        assert ll.is_empty() is False

    def test_iter(self):
        ll: LinkedList[int] = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert list(ll) == [1, 2, 3]

    def test_repr(self):
        ll: LinkedList[int] = LinkedList()
        ll.append(1)
        ll.append(2)
        assert repr(ll) == "LinkedList([1, 2])"
