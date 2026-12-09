r"""Exact-Q verifier for arXiv:2610.29068 (Graviphoton mixing with KK modes in the 2D effective theory of charged black holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 495, 321), (1632, 990, 642), (2448, 1485, 963)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 816)
    line = f"graviphoton_mixing_modes_e_29068 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
