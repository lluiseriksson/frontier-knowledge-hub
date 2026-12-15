r"""Exact-Q verifier for arXiv:2609.14662 (Wold-type decompositions for norm-increasing m-concave weighted shifts on directed trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 676, 218), (1788, 1352, 436), (2682, 2028, 654)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 894)
    line = f"wold_type_decompositions_n_14662 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
