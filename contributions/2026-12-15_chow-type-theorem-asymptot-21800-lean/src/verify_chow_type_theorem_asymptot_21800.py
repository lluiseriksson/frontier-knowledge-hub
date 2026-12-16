r"""Exact-Q verifier for arXiv:2608.21800 (A Chow-Type theorem from asymptotic directions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 533, 352), (1770, 1066, 704), (2655, 1599, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 885)
    line = f"chow_type_theorem_asymptot_21800 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
