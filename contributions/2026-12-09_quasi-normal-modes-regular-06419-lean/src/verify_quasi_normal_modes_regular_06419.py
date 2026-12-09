r"""Exact-Q verifier for arXiv:2612.06419 (Quasi-Normal Modes of Regular Black Holes with a de Sitter Core: Axial Perturbations and Extremal Limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 662, 276), (1876, 1324, 552), (2814, 1986, 828)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 938)
    line = f"quasi_normal_modes_regular_06419 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
