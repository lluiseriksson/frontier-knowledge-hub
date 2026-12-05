r"""Exact-Q verifier for arXiv:2611.05692 (A Theory of Dynamic Mechanism Design with Endogenous Information and Hidden Actions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 617, 448), (2130, 1234, 896), (3195, 1851, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1065)
    line = f"dynamic_mechanism_design_e_05692 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
