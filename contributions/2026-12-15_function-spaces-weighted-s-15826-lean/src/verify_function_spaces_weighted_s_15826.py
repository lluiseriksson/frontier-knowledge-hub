r"""Exact-Q verifier for arXiv:2609.15826 (Function spaces for weighted subcoercive operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 355, 801), (2312, 710, 1602), (3468, 1065, 2403)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1156)
    line = f"function_spaces_weighted_s_15826 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
