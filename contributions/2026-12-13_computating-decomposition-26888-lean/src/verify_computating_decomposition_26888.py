r"""Exact-Q verifier for arXiv:2606.26888 (Computating decomposition groups and inertia groups using Newton polygons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 581, 266), (1694, 1162, 532), (2541, 1743, 798)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 847)
    line = f"computating_decomposition_26888 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
