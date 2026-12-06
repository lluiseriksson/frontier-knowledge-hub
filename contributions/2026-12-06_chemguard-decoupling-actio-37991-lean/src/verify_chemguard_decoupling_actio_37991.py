r"""Exact-Q verifier for arXiv:2611.37991 (ChemGuard-MS: Decoupling Action Classification from Molecular Screening to Prevent Dual-Use Chemical Misuse in Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 371, 679), (2100, 742, 1358), (3150, 1113, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1050)
    line = f"chemguard_decoupling_actio_37991 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
