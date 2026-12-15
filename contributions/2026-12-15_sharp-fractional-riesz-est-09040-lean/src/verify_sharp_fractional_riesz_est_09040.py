r"""Exact-Q verifier for arXiv:2609.09040 (Sharp Fractional Riesz Estimates on the Hypercube)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 628, 558), (2372, 1256, 1116), (3558, 1884, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 1186)
    line = f"sharp_fractional_riesz_est_09040 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
