import string
import unittest

from main import generate_password


class GeneratePasswordTest(unittest.TestCase):
    def test_includes_every_selected_type(self):
        for _ in range(50):
            password = generate_password(8, True, True, True, True)
            self.assertEqual(len(password), 8)
            self.assertTrue(any(c.isupper() for c in password))
            self.assertTrue(any(c.islower() for c in password))
            self.assertTrue(any(c.isdigit() for c in password))
            self.assertTrue(any(c in "!@#$%^&*" for c in password))

    def test_only_digits_when_only_digits_selected(self):
        password = generate_password(10, False, False, True, False)
        self.assertTrue(all(c in string.digits for c in password))

    def test_length_must_be_a_whole_number(self):
        with self.assertRaises(ValueError):
            generate_password(8.5, True, True, True, True)
        with self.assertRaises(ValueError):
            generate_password(True, True, True, True, True)

    def test_length_too_long(self):
        with self.assertRaises(ValueError):
            generate_password(257, True, True, True, True)

    def test_length_too_short_for_selected_types(self):
        with self.assertRaises(ValueError):
            generate_password(3, True, True, True, True)


if __name__ == "__main__":
    unittest.main()
