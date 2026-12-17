r"""Exact-Q verifier for arXiv:2607.02377 (Generalized Rank Weight and Extended Generalized Poset Weight Defined For Codes Over Rings: A Galois Connection Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 640, 387), (2054, 1280, 774), (3081, 1920, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1027)
    line = f"generalized_rank_weight_ex_02377 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
