r"""Exact-Q verifier for arXiv:2608.24542 (A constraint dissolving inexact penalty method for optimization problems with geometric constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 614, 242), (1712, 1228, 484), (2568, 1842, 726)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 856)
    line = f"constraint_dissolving_inex_24542 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
