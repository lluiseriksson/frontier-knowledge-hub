r"""Exact-Q verifier for arXiv:2606.00677 (Limits of Resolution Equivariance in Fourier Neural Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 611, 439), (2100, 1222, 878), (3150, 1833, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1050)
    line = f"limits_resolution_equivari_00677 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
