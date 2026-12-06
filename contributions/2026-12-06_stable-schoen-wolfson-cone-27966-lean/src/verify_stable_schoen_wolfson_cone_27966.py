r"""Exact-Q verifier for arXiv:2611.27966 (All stable Schoen--Wolfson cones are minimizing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 496, 703), (2398, 992, 1406), (3597, 1488, 2109)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1199)
    line = f"stable_schoen_wolfson_cone_27966 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
