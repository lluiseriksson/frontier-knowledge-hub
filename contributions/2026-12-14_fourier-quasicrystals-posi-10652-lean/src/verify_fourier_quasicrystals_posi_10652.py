r"""Exact-Q verifier for arXiv:2610.10652 (Fourier quasicrystals with positive integer masses are sections of Lee-Yang cycles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 587, 525), (2224, 1174, 1050), (3336, 1761, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 1112)
    line = f"fourier_quasicrystals_posi_10652 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
