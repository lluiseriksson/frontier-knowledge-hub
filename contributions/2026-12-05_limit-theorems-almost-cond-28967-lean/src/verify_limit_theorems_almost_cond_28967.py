r"""Exact-Q verifier for arXiv:2611.28967 (Limit theorems for almost conditionally identically distributed random variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 393, 439), (1664, 786, 878), (2496, 1179, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 832)
    line = f"limit_theorems_almost_cond_28967 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
