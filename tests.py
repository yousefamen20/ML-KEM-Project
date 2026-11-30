
import unittest
import pykyber

from kem import generate_keypair, encapsulate, decapsulate


class TestMLKEM(unittest.TestCase):

    def setUp(self):
        # Generate Alice's keys
        self.alice, self.public_key = generate_keypair()

        # Bob performs encapsulation
        self.ciphertext, self.bob_secret = encapsulate(
            self.public_key
        )

    # TEST 1: Normal Communication
    def test_valid_communication(self):

        alice_secret = decapsulate(
            self.alice,
            self.ciphertext
        )

        self.assertEqual(
            self.bob_secret,
            alice_secret
        )

    # TEST 2: Modified Ciphertext
    def test_modified_ciphertext(self):

        modified = bytearray(self.ciphertext)

        modified[0] ^= 1

        modified = bytes(modified)

        modified_secret = decapsulate(
            self.alice,
            modified
        )

        self.assertNotEqual(
            self.bob_secret,
            modified_secret
        )

    # TEST 3: Wrong Private Key
    def test_wrong_private_key(self):

        wrong_alice = pykyber.ML_KEM_768()

        wrong_secret = decapsulate(
            wrong_alice,
            self.ciphertext
        )

        self.assertNotEqual(
            self.bob_secret,
            wrong_secret
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
