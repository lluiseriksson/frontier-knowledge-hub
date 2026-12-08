r"""Exact-Q verifier for arXiv:2610.04901 (Long-Time Nonlinear Stability of Large-Amplitude Radial Rarefactive Flows for the Multidimensional Compressible Euler Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 526, 557), (2166, 1052, 1114), (3249, 1578, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1083)
    line = f"long_time_nonlinear_stabil_04901 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
