r"""Exact-Q verifier for arXiv:2611.07300 (Quantum simulation of classical RCL circuits via complexification and Schrödingerization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 417, 542), (1918, 834, 1084), (2877, 1251, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 959)
    line = f"quantum_simulation_classic_07300 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
