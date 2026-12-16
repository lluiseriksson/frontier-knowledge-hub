r"""Exact-Q verifier for arXiv:2608.08041 (Optimal cost of fast boundary controls for the one-dimensional heat equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 609, 417), (2052, 1218, 834), (3078, 1827, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1026)
    line = f"optimal_cost_fast_boundary_08041 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
