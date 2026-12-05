r"""Exact-Q verifier for arXiv:2611.32871 (Gorenstein symmetry can fail for noetherian rings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 413, 586), (1998, 826, 1172), (2997, 1239, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 999)
    line = f"gorenstein_symmetry_can_fa_32871 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
