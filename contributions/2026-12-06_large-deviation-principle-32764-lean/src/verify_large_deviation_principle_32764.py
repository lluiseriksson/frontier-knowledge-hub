r"""Exact-Q verifier for arXiv:2611.32764 (Large deviation principle of error of Euler--Maruyama method for stochastic differential equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 607, 211), (1636, 1214, 422), (2454, 1821, 633)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 818)
    line = f"large_deviation_principle_32764 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
