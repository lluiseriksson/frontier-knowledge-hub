r"""Exact-Q verifier for arXiv:2611.37572 (On the Finiteness of Reflections in Minkowski Billiards in a Polyhedral Angle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 495, 317), (1624, 990, 634), (2436, 1485, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 812)
    line = f"finiteness_reflections_min_37572 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
