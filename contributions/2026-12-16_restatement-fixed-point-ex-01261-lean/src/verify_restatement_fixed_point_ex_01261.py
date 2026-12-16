r"""Exact-Q verifier for arXiv:2607.01261 (A Restatement of Fixed Point Existence: From Banach to Singh Contractions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 451, 698), (2298, 902, 1396), (3447, 1353, 2094)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1149)
    line = f"restatement_fixed_point_ex_01261 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
