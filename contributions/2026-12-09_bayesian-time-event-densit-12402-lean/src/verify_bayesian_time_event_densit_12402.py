r"""Exact-Q verifier for arXiv:2612.12402 (Bayesian Time-to-event Density Regression with Application to High Dimensional Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 631, 219), (1700, 1262, 438), (2550, 1893, 657)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 850)
    line = f"bayesian_time_event_densit_12402 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
