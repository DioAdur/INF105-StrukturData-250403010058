"""Modul Queue kustom berbasis Linked List untuk BFS (INF105 - Praktikum 09)."""


class QueueNode:
    """Simpul internal untuk antrean BFS."""

    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedQueue:
    """Implementasi ADT Queue berbasis Linked List dari scratch."""

    def __init__(self):
        self._front = None
        self._rear = None
        self._size = 0

    def is_empty(self):
        """Mengembalikan True jika antrean kosong."""
        return self._front is None

    def enqueue(self, data):
        """Menambahkan data ke belakang antrean, O(1)."""
        new_node = QueueNode(data)
        if self.is_empty():
            self._front = new_node
        else:
            self._rear.next = new_node
        self._rear = new_node
        self._size += 1

    def dequeue(self):
        """Mengambil data dari depan antrean, O(1)."""
        if self.is_empty():
            raise IndexError("Queue Underflow: Antrean kosong!")
        removed_data = self._front.data
        self._front = self._front.next
        if self._front is None:
            self._rear = None
        self._size -= 1
        return removed_data

    def size(self):
        """Mengembalikan jumlah elemen dalam antrean."""
        return self._size
