import unittest

from app import fib, fibonacci_sequence


class TestFibonacci(unittest.TestCase):
    def test_fib_base_and_sequence(self):
        self.assertEqual([fib(i) for i in range(8)], [0, 1, 1, 2, 3, 5, 8, 13])

    def test_fib_large_value_is_fast(self):
        self.assertEqual(fib(50), 12586269025)

    def test_fibonacci_sequence(self):
        self.assertEqual(fibonacci_sequence(0), [])
        self.assertEqual(fibonacci_sequence(5), [0, 1, 1, 2, 3])

    def test_invalid_inputs_raise(self):
        with self.assertRaises(ValueError):
            fib(-1)
        with self.assertRaises(TypeError):
            fib(3.5)  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
