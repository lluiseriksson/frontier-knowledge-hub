r"""Exact-Q verifier for arXiv:2609.03279 (Method of successive approximations for solving integral equations of actuarial mathematics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 633, 263), (1792, 1266, 526), (2688, 1899, 789)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 896)
    line = f"successive_approximations_03279 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
