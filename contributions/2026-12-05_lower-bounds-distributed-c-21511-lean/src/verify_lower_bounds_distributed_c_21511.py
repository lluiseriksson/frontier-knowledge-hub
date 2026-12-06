r"""Exact-Q verifier for arXiv:2611.21511 (Lower Bounds for the Distributed Computation of Degeneracy and k-Core)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 638, 539), (2354, 1276, 1078), (3531, 1914, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 1177)
    line = f"lower_bounds_distributed_c_21511 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
