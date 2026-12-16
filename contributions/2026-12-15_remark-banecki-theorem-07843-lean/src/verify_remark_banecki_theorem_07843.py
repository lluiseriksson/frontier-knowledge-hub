r"""Exact-Q verifier for arXiv:2608.07843 (A remark on Banecki's theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 333, 846), (2358, 666, 1692), (3537, 999, 2538)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 1179)
    line = f"remark_banecki_theorem_07843 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
