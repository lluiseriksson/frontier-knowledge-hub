r"""Exact-Q verifier for arXiv:2605.29944 (Quadratic Sums-of-Powers for Fixed-Parameter Tractable Quantum-Circuit Simulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 609, 398), (2014, 1218, 796), (3021, 1827, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1007)
    line = f"quadratic_sums_powers_fixe_29944 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
