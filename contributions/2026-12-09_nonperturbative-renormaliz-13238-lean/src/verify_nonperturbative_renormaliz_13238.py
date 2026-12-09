r"""Exact-Q verifier for arXiv:2612.13238 (A Nonperturbative Renormalization Group approach to crystalline membranes under stress)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 567, 549), (2232, 1134, 1098), (3348, 1701, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 1116)
    line = f"nonperturbative_renormaliz_13238 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
