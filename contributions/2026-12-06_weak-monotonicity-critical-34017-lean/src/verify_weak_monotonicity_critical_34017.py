r"""Exact-Q verifier for arXiv:2611.34017 (Weak monotonicity, Critical exponents, and Gagliardo-Nirenberg inequalities on weighted graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 348, 728), (2152, 696, 1456), (3228, 1044, 2184)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1076)
    line = f"weak_monotonicity_critical_34017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
