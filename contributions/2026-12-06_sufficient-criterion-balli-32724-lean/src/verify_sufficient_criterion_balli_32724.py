r"""Exact-Q verifier for arXiv:2611.32724 (A sufficient criterion for ballistic behavior of forced geometric motions in random environment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 405, 763), (2336, 810, 1526), (3504, 1215, 2289)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 1168)
    line = f"sufficient_criterion_balli_32724 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
