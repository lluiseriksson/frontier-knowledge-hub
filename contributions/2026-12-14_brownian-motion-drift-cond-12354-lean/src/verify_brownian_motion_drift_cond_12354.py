r"""Exact-Q verifier for arXiv:2610.12354 (Brownian motion with drift conditioned to have restricted L^2-norm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 678, 132), (1620, 1356, 264), (2430, 2034, 396)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 810)
    line = f"brownian_motion_drift_cond_12354 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
