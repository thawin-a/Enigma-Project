"""Additional tests for the classroom Enigma exercises."""

import unittest

from bombe_starter_simplified import BombeSimulator, CribMenu, crib_alignments
from enigma import make_machine


class BombeStudentTests(unittest.TestCase):
    def test_crib_longer_than_ciphertext(self):
        self.assertEqual(crib_alignments("AB", "ABC"), [])
        with self.assertRaises(ValueError):
            CribMenu("AB", "ABC", 0)

    def test_hypothesis_exceeding_pair_limit_is_rejected(self):
        simulator = BombeSimulator("QAXD", "AB")
        with self.assertRaisesRegex(ValueError, "Too many plugboard pairs"):
            simulator.propagate(simulator.menu(0), ("I", "II", "III"), "AAA", "Y", "Z", max_pairs=0)

    def test_one_letter_crib_can_have_multiple_matching_keys(self):
        ciphertext = make_machine().process_text("A")
        simulator = BombeSimulator(ciphertext, "A")
        matches = simulator.search_no_plugboard(orders=[("I", "II", "III")], offsets=[0])
        self.assertGreater(len(matches), 1)
        self.assertIn((("I", "II", "III"), "AAA", 0), matches)


if __name__ == "__main__":
    unittest.main()
