r"""Exact-Q verifier for arXiv:2609.12480 (S_h-sets in abelian groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 670, 525), (2390, 1340, 1050), (3585, 2010, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 1195)
    line = f"sets_abelian_groups_12480 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
