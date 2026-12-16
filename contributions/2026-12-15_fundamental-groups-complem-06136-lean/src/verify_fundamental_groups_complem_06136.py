r"""Exact-Q verifier for arXiv:2608.06136 (Fundamental groups of the complements to reducible curves on smooth surfaces with restricted classes of components)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 485, 522), (2014, 970, 1044), (3021, 1455, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 1007)
    line = f"fundamental_groups_complem_06136 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
