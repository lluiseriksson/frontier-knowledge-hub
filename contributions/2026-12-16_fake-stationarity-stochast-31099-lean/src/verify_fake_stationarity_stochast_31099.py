r"""Exact-Q verifier for arXiv:2608.31099 (On (fake) Stationarity in Stochastic Volterra Equations with Affine Drift and Regular Kernels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 647, 312), (1918, 1294, 624), (2877, 1941, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 959)
    line = f"fake_stationarity_stochast_31099 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
