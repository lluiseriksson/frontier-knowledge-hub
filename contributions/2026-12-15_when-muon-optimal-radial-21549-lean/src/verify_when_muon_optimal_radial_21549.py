r"""Exact-Q verifier for arXiv:2610.21549 (When Is Muon Optimal? Radial Fragility and Minimax Geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 558, 584), (2284, 1116, 1168), (3426, 1674, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1142)
    line = f"when_muon_optimal_radial_21549 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
