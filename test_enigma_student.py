"""Independent tests for the Enigma simulator."""

import unittest

from enigma import ALPHABET, REFLECTOR_B, ROTOR_SPECS, Plugboard, Reflector, Rotor, make_machine


class EnigmaTests(unittest.TestCase):
    def test_repeated_a_reference_vector(self):
        self.assertEqual(make_machine().process_text("AAAAA"), "BDZGO")

    def test_hello_world_reference_vector(self):
        self.assertEqual(make_machine().process_text("HELLOWORLD"), "ILBDAAMTAZ")

    def test_plugboard_rejects_overlapping_pairs(self):
        with self.assertRaises(ValueError):
            Plugboard(("AB", "BC"))

    def test_rotor_rejects_invalid_position(self):
        rotor = Rotor("I", *ROTOR_SPECS["I"], position="D")
        with self.assertRaises(ValueError):
            rotor.position = "ZZ"
        self.assertEqual(rotor.position, "D")

    def test_forward_and_backward_are_inverses(self):
        rotor = Rotor("I", *ROTOR_SPECS["I"])
        for position in ALPHABET:
            rotor.position = position
            for signal in range(26):
                self.assertEqual(rotor.backward(rotor.forward(signal)), signal)

    def test_double_step(self):
        machine = make_machine(positions="ADU")
        for expected in ("ADV", "AEW", "BFX"):
            machine.encipher_letter("A")
            self.assertEqual(machine.positions, expected)

    def test_nonletters_are_skipped_without_stepping(self):
        machine = make_machine()
        self.assertEqual(machine.process_text("A, a 9a!"), "BDZ")
        self.assertEqual(machine.positions, "AAD")

    def test_round_trip(self):
        settings = {"positions": "MCK", "pairs": ("AB", "CD", "EF")}
        ciphertext = make_machine(**settings).process_text("ATTACK")
        self.assertEqual(make_machine(**settings).process_text(ciphertext), "ATTACK")

    def test_invalid_reset_is_atomic(self):
        machine = make_machine(positions="MCK")
        with self.assertRaises(ValueError):
            machine.set_positions("AB!")
        self.assertEqual(machine.positions, "MCK")

    def test_reflector_is_reciprocal_without_fixed_points(self):
        reflector = Reflector(REFLECTOR_B)
        for signal in range(26):
            reflected = reflector.reflect(signal)
            self.assertNotEqual(reflected, signal)
            self.assertEqual(reflector.reflect(reflected), signal)


if __name__ == "__main__":
    unittest.main()
