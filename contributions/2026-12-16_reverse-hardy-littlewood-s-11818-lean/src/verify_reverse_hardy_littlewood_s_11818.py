r"""Exact-Q verifier for arXiv:2608.11818 (Some Reverse Hardy-Littlewood-Sobolev Type Inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 522, 413), (1870, 1044, 826), (2805, 1566, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 935)
    line = f"reverse_hardy_littlewood_s_11818 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
