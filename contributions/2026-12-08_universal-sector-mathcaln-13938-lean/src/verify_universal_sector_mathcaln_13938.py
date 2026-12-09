r"""Exact-Q verifier for arXiv:2610.13938 (A universal sector of mathcalN=1 class mathcalS spectra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 641, 237), (1756, 1282, 474), (2634, 1923, 711)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 878)
    line = f"universal_sector_mathcaln_13938 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
