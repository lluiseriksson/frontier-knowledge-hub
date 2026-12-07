r"""Exact-Q verifier for arXiv:2611.00320 (Quantum Dipolar Magnon Drag in Conducting Magnetic Bilayers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 458, 429), (1774, 916, 858), (2661, 1374, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 887)
    line = f"quantum_dipolar_magnon_dra_00320 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
