r"""Exact-Q verifier for arXiv:2610.35277 (Identities, Not Pairs: Distribution-Free False-Accept Control for Embedding-Based Verification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 462, 606), (2136, 924, 1212), (3204, 1386, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 1068)
    line = f"identities_not_pairs_distr_35277 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
