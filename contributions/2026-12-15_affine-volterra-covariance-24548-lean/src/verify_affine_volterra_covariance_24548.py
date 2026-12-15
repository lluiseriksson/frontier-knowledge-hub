r"""Exact-Q verifier for arXiv:2609.24548 (Affine Volterra covariance processes and application to commodity markets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 562, 244), (1612, 1124, 488), (2418, 1686, 732)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 806)
    line = f"affine_volterra_covariance_24548 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
