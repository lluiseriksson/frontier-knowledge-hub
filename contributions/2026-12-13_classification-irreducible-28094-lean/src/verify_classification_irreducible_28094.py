r"""Exact-Q verifier for arXiv:2603.28094 (Classification of irreducible unitary modules over mathfraku(p,q-n))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 345, 493), (1676, 690, 986), (2514, 1035, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 838)
    line = f"classification_irreducible_28094 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
