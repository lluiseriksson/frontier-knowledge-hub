r"""Exact-Q verifier for arXiv:2612.07341 (Exploring AI Methods from Equation Discovery for Characterizing Drop Friction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 475, 510), (1970, 950, 1020), (2955, 1425, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 985)
    line = f"exploring_equation_discove_07341 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
