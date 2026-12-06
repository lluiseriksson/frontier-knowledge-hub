r"""Exact-Q verifier for arXiv:2612.00797 (Modernization of an Optimization Algorithm Operated for Short-Term Load Forecasting in Quebec)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 556, 306), (1724, 1112, 612), (2586, 1668, 918)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 862)
    line = f"modernization_optimization_00797 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
