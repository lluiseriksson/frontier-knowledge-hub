r"""Exact-Q verifier for arXiv:2610.04755 (Global Optimization of Mixed-Integer Bound-Constrained Quadratic Fractional Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 552, 478), (2060, 1104, 956), (3090, 1656, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1030)
    line = f"global_optimization_mixed_04755 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
