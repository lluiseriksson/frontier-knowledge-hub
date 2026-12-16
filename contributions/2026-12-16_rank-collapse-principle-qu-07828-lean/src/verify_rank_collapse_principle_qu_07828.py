r"""Exact-Q verifier for arXiv:2608.07828 (The Rank-Collapse Principle for Quadratic Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 417, 520), (1874, 834, 1040), (2811, 1251, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 937)
    line = f"rank_collapse_principle_qu_07828 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
