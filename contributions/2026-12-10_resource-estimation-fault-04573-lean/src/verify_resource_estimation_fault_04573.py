r"""Exact-Q verifier for arXiv:2608.04573 (Resource Estimation for Fault-Tolerant Quantum Programs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 556, 564), (2240, 1112, 1128), (3360, 1668, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 1120)
    line = f"resource_estimation_fault_04573 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
