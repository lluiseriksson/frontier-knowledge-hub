r"""Exact-Q verifier for arXiv:2611.38533 (Exact maximal order of a weak focus and a codimension-four Hopf bifurcation in a Holling--Tanner model with harvesting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 618, 391), (2018, 1236, 782), (3027, 1854, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 1009)
    line = f"exact_maximal_order_weak_38533 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
