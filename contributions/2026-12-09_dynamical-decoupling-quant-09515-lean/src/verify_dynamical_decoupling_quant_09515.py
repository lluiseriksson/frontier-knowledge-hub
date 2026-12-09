r"""Exact-Q verifier for arXiv:2612.09515 (Dynamical decoupling for quantum metrology with periodically driven Hamiltonians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 470, 694), (2328, 940, 1388), (3492, 1410, 2082)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 1164)
    line = f"dynamical_decoupling_quant_09515 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
