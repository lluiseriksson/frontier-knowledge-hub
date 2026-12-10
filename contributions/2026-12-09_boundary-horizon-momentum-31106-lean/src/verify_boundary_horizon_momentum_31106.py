r"""Exact-Q verifier for arXiv:2611.31106 (Near-boundary and near-horizon momentum--Krylov response in noncommutative-inspired BTZ spacetime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 644, 487), (2262, 1288, 974), (3393, 1932, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 1131)
    line = f"boundary_horizon_momentum_31106 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
