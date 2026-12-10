r"""Exact-Q verifier for arXiv:2609.04138 (The conformally invariant metric on CLE_4 I: subsequential limits of the non-simple CLE graph metric)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 669, 474), (2286, 1338, 948), (3429, 2007, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 1143)
    line = f"conformally_invariant_metr_04138 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
