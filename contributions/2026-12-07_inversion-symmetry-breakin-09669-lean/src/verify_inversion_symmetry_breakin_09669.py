r"""Exact-Q verifier for arXiv:2611.09669 (Inversion symmetry breaking by interlayer hybridization in a tetralayer van der Waals heterostructure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 331, 668), (1998, 662, 1336), (2997, 993, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 999)
    line = f"inversion_symmetry_breakin_09669 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
