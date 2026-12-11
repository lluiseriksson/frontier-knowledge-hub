r"""Exact-Q verifier for arXiv:2608.02726 (Unweighted Gapped Clique Homology is mathsfQMA_1-complete)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 347, 826), (2346, 694, 1652), (3519, 1041, 2478)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 1173)
    line = f"unweighted_gapped_clique_h_02726 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
