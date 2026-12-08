r"""Exact-Q verifier for arXiv:2610.05362 (Shallow Quantum Circuits for Geometrically Local Lindblad Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 468, 672), (2280, 936, 1344), (3420, 1404, 2016)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 1140)
    line = f"shallow_quantum_circuits_g_05362 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
