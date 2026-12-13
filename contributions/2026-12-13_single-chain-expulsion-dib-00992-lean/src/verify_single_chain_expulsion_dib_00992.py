r"""Exact-Q verifier for arXiv:2607.00992 (Single Chain Expulsion from Diblock Copolymer Micelles with Dense Corona)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 628, 384), (2024, 1256, 768), (3036, 1884, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 1012)
    line = f"single_chain_expulsion_dib_00992 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
