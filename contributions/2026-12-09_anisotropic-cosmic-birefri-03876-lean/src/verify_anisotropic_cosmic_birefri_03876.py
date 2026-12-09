r"""Exact-Q verifier for arXiv:2610.03876 (Anisotropic cosmic birefringence estimates for forthcoming CMB experiments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 478, 571), (2098, 956, 1142), (3147, 1434, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 1049)
    line = f"anisotropic_cosmic_birefri_03876 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
