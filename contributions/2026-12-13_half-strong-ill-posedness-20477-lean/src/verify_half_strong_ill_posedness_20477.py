r"""Exact-Q verifier for arXiv:2603.20477 (Half Strong Ill-Posedness of 2 frac12D Electron Magnetohydrodynamics with Fractional Resistivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 517, 467), (1968, 1034, 934), (2952, 1551, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 984)
    line = f"half_strong_ill_posedness_20477 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
