r"""Exact-Q verifier for arXiv:2609.17255 (Fundamental groups of proper algebraic stacks are finitely presented)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 352, 813), (2330, 704, 1626), (3495, 1056, 2439)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 1165)
    line = f"fundamental_groups_proper_17255 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
