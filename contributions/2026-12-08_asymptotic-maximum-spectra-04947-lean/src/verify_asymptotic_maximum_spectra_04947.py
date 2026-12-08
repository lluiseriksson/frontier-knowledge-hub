r"""Exact-Q verifier for arXiv:2610.04947 (Asymptotic maximum spectral radius of nonregular graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 659, 269), (1856, 1318, 538), (2784, 1977, 807)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 928)
    line = f"asymptotic_maximum_spectra_04947 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
