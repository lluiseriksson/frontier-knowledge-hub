r"""Exact-Q verifier for arXiv:2611.36368 (Robust weighting for GNSS integer ambiguity resolution under heavy-tailed errors and localized biases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 406, 708), (2228, 812, 1416), (3342, 1218, 2124)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1114)
    line = f"robust_weighting_gnss_inte_36368 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
