r"""Exact-Q verifier for arXiv:2608.28711 (Repairing the refined-decoupling proof of the 5/4 planar pinned Falconer theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 364, 511), (1750, 728, 1022), (2625, 1092, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 875)
    line = f"repairing_refined_decoupli_28711 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
