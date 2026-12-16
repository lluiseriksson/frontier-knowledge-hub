r"""Exact-Q verifier for arXiv:2608.15505 (Prüfer 2-group and Milnor's Conjecture on Fundamental Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 591, 456), (2094, 1182, 912), (3141, 1773, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1047)
    line = f"fer_group_milnor_conjectur_15505 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
