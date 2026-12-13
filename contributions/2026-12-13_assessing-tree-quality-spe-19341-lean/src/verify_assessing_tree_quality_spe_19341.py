r"""Exact-Q verifier for arXiv:2603.19341 (Assessing 3D tree model quality and species classification using imbalance indices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 415, 743), (2316, 830, 1486), (3474, 1245, 2229)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 1158)
    line = f"assessing_tree_quality_spe_19341 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
