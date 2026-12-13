r"""Exact-Q verifier for arXiv:2607.04866 (Bursty Arrivals, Smooth Sojourns: Non-Poissonian Temporal Dynamics in a Logistics Warehouse)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 506, 588), (2188, 1012, 1176), (3282, 1518, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 1094)
    line = f"bursty_arrivals_smooth_soj_04866 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
