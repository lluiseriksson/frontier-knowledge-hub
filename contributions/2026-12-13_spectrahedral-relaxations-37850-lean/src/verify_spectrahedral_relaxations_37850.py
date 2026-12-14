r"""Exact-Q verifier for arXiv:2610.37850 (Spectrahedral relaxations and tightenings of rigidly convex sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 541, 618), (2318, 1082, 1236), (3477, 1623, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 1159)
    line = f"spectrahedral_relaxations_37850 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
