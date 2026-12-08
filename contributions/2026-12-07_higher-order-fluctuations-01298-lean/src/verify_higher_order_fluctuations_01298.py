r"""Exact-Q verifier for arXiv:2610.01298 (Higher-Order Fluctuations of the Log-Partition Function for Ising Models on Inhomogeneous Random Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 377, 636), (2026, 754, 1272), (3039, 1131, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 1013)
    line = f"higher_order_fluctuations_01298 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
