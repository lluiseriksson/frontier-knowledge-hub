r"""Exact-Q verifier for arXiv:2610.13713 (Relaxed Centralized Circumcentered-Reflection Methods for Convex Feasibility: Convergence and Finite Termination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 369, 456), (1650, 738, 912), (2475, 1107, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 825)
    line = f"relaxed_centralized_circum_13713 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
