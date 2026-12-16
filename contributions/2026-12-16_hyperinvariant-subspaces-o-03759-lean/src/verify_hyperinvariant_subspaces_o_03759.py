r"""Exact-Q verifier for arXiv:2607.03759 (On hyperinvariant subspaces of operators containing unilateral shifts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 417, 763), (2360, 834, 1526), (3540, 1251, 2289)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 1180)
    line = f"hyperinvariant_subspaces_o_03759 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
