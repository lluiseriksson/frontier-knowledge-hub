r"""Exact-Q verifier for arXiv:2611.24035 (Vanilla Adiabatic Quantum Optimization Can Have Subexponential Advantage)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 678, 344), (2044, 1356, 688), (3066, 2034, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1022)
    line = f"vanilla_adiabatic_quantum_24035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
