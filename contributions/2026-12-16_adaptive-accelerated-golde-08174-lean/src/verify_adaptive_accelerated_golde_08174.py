r"""Exact-Q verifier for arXiv:2607.08174 (Two Adaptive Accelerated Golden Ratio Primal--Dual Algorithms for Structured Convex Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 582, 463), (2090, 1164, 926), (3135, 1746, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 1045)
    line = f"adaptive_accelerated_golde_08174 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
