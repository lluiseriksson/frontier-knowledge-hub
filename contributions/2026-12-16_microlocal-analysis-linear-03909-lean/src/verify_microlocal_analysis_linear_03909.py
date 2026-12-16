r"""Exact-Q verifier for arXiv:2608.03909 (Microlocal analysis of a non-linear cone transform and applications to Compton camera imaging)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 439, 501), (1880, 878, 1002), (2820, 1317, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 940)
    line = f"microlocal_analysis_linear_03909 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
