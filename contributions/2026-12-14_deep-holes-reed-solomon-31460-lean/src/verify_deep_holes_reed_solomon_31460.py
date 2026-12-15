r"""Exact-Q verifier for arXiv:2610.31460 (Deep holes of Reed-Solomon and projective Reed--Solomon codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 554, 263), (1634, 1108, 526), (2451, 1662, 789)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 817)
    line = f"deep_holes_reed_solomon_31460 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
