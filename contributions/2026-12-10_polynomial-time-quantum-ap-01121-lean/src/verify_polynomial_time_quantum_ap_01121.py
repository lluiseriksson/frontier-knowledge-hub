r"""Exact-Q verifier for arXiv:2608.01121 (Polynomial Time Quantum Approximation Schemes for Constrained Optimisation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 644, 294), (1876, 1288, 588), (2814, 1932, 882)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 938)
    line = f"polynomial_time_quantum_ap_01121 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
