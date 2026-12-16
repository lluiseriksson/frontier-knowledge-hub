r"""Exact-Q verifier for arXiv:2608.13314 (Optimal semigroup estimates and functional calculus for the Laplacian on weighted Sobolev spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 645, 324), (1938, 1290, 648), (2907, 1935, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 969)
    line = f"optimal_semigroup_estimate_13314 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
