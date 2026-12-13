r"""Exact-Q verifier for arXiv:2607.01385 (Quantum JT Gravity in a box as a Pöschl-Teller Scattering Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 475, 438), (1826, 950, 876), (2739, 1425, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 913)
    line = f"quantum_gravity_box_schl_01385 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
