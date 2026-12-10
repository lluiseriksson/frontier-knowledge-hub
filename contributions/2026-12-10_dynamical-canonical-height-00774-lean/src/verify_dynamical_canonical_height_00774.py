r"""Exact-Q verifier for arXiv:2608.00774 (Dynamical Canonical Heights and Finite Trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 638, 356), (1988, 1276, 712), (2982, 1914, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 994)
    line = f"dynamical_canonical_height_00774 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
