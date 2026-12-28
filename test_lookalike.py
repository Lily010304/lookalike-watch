import unittest
from lookalike import score, rank, distance

class Tests(unittest.TestCase):
    def test_real_and_subdomain_are_safe(self):
        self.assertEqual(score("example.bh", "login.example.bh")[0], 0)
    def test_digit_swap(self): self.assertEqual(score("example.bh", "examp1e.bh")[0], 90)
    def test_cyrillic(self): self.assertEqual(score("example.bh", "ex\u0430mple.bh")[0], 90)
    def test_punycode(self):
        self.assertEqual(score("example.bh", "ex\u0430mple".encode("idna").decode() + ".bh")[0], 90)
    def test_transposition_is_one_edit(self): self.assertEqual(distance("exmaple", "example"), 1)
    def test_bait_raises_score(self):
        self.assertGreater(score("example.bh", "example-login.com")[0], score("example.bh", "myexample.com")[0])
    def test_unrelated_filtered(self): self.assertEqual(rank("example.bh", ["weather.com"]), [])

if __name__ == "__main__": unittest.main()
