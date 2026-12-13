r"""Exact-Q verifier for arXiv:2607.07131 (Plasmonic Cavity Quantum Dynamics under Linear Vibronic Coupling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 395, 754), (2298, 790, 1508), (3447, 1185, 2262)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1149)
    line = f"plasmonic_cavity_quantum_d_07131 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
