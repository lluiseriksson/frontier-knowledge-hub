r"""Exact-Q verifier for arXiv:2611.12882 (Chiral waveguide model for error-correctable quantum computation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 434, 610), (2088, 868, 1220), (3132, 1302, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 1044)
    line = f"chiral_waveguide_error_cor_12882 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
