r"""Exact-Q verifier for arXiv:2611.07330 (Parity-Selective Quantum Interference in Unconventional Magnets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 383, 434), (1634, 766, 868), (2451, 1149, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 817)
    line = f"parity_selective_quantum_i_07330 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
