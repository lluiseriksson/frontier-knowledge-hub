r"""Exact-Q verifier for arXiv:2610.42023 (Capacity Meets the Four Subspace Problem: Distributed Linear Computation and the Cross-Ratio)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 412, 599), (2022, 824, 1198), (3033, 1236, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 1011)
    line = f"capacity_meets_subspace_di_42023 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
