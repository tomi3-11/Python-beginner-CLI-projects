import unittest

from priority_queue import PriorityQueue


class PriorityQueueTests(unittest.TestCase):
    def test_peek_returns_next_item_without_removing_it(self):
        queue = PriorityQueue()
        queue.push("low", 1)
        queue.push("high", 3)
        self.assertEqual(queue.peek(), "high")
        self.assertEqual(queue.size(), 2)
        self.assertEqual(queue.pop(), "high")
        self.assertEqual(queue.peek(), "low")

    def test_peek_empty_queue(self):
        with self.assertRaises(IndexError):
            PriorityQueue().peek()


if __name__ == "__main__":
    unittest.main()
