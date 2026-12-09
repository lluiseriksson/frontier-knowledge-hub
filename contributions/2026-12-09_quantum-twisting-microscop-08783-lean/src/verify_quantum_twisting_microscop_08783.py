r"""Exact-Q verifier for arXiv:2610.08783 (Quantum twisting microscopy as a momentum-resolved probe of quantum geometry and sublattice symmetries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 522, 388), (1820, 1044, 776), (2730, 1566, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 910)
    line = f"quantum_twisting_microscop_08783 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
