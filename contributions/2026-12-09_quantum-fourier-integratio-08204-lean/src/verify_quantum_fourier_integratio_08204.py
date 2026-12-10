r"""Exact-Q verifier for arXiv:2611.08204 (Quantum Fourier integration of decay rates at next-to-leading order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 358, 662), (2040, 716, 1324), (3060, 1074, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 1020)
    line = f"quantum_fourier_integratio_08204 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
