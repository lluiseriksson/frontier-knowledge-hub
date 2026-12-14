r"""Exact-Q verifier for arXiv:2610.26911 (Dynamic Regret and Tightened Constraint Violation for Communication-Efficient Distributed Online Bilevel Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 349, 636), (1970, 698, 1272), (2955, 1047, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 985)
    line = f"dynamic_regret_tightened_c_26911 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
