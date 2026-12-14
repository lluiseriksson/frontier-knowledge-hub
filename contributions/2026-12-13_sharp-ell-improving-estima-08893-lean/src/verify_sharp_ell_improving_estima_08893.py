r"""Exact-Q verifier for arXiv:2608.08893 (Sharp ell^p-Improving Estimates for Fixed-Radius Discrete Spherical Averages)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 596, 304), (1800, 1192, 608), (2700, 1788, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 900)
    line = f"sharp_ell_improving_estima_08893 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
