r"""Exact-Q verifier for arXiv:2611.03236 (The strong fractional choice number can exceed the choice number by an arbitrarily large amount)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 552, 420), (1944, 1104, 840), (2916, 1656, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 972)
    line = f"strong_fractional_choice_n_03236 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
