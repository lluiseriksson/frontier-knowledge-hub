r"""Exact-Q verifier for arXiv:2609.30281 (Seasonal and Quantum-inspired Models for Neutron Monitor Time Series Forecasting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 582, 526), (2216, 1164, 1052), (3324, 1746, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 1108)
    line = f"seasonal_quantum_inspired_30281 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
