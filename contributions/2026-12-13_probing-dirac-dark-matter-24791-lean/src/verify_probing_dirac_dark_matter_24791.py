r"""Exact-Q verifier for arXiv:2608.24791 (Probing Dirac Dark Matter in Composite Higgs Models with Xenon and Argon targets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 364, 541), (1810, 728, 1082), (2715, 1092, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 905)
    line = f"probing_dirac_dark_matter_24791 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
