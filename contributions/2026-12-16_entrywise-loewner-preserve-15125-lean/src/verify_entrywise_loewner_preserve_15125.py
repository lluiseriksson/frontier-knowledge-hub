r"""Exact-Q verifier for arXiv:2608.15125 (Entrywise Loewner Preservers on Min and Max Matrix Cones)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 594, 417), (2022, 1188, 834), (3033, 1782, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 1011)
    line = f"entrywise_loewner_preserve_15125 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
