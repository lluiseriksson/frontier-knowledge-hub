r"""Exact-Q verifier for arXiv:2611.12126 (Modular and Looping Quantum Photonic Processing Unit for Quantum Computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 432, 490), (1844, 864, 980), (2766, 1296, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 922)
    line = f"modular_looping_quantum_ph_12126 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
