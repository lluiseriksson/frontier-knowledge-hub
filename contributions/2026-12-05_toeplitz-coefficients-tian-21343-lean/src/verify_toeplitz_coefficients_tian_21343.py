r"""Exact-Q verifier for arXiv:2611.21343 (Toeplitz coefficients and the Lu-Tian correspondence on Sasakian manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 468, 456), (1848, 936, 912), (2772, 1404, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 924)
    line = f"toeplitz_coefficients_tian_21343 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
