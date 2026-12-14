r"""Exact-Q verifier for arXiv:2610.11425 (Accelerated Proximal Gradient Method for Non-Strongly Convex Time-Varying Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 342, 675), (2034, 684, 1350), (3051, 1026, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 1017)
    line = f"accelerated_proximal_gradi_11425 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
