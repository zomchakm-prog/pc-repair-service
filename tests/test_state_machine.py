import unittest

from src.state_machine import transition


class StateMachineTests(unittest.TestCase):

    def test_allowed_transition(self):
        result = transition("Created", "accept")
        self.assertEqual(result, "Accepted")

    def test_refused_transition(self):
        with self.assertRaises(ValueError):
            transition("Cancelled", "accept")

    def test_complete_repair(self):
        result = transition("InProgress", "completeRepair")
        self.assertEqual(result, "Completed")


if __name__ == "__main__":
    unittest.main()