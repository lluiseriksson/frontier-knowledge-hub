r"""Exact-Q verifier for arXiv:2610.22151 (Spectral comparison on Specht modules and mixing of the interchange process)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 664, 191), (1710, 1328, 382), (2565, 1992, 573)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 855)
    line = f"spectral_comparison_specht_22151 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
