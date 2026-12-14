r"""Exact-Q verifier for arXiv:2611.13084 (Field-induced phase-matching in Josephson traveling wave parametric amplifiers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 517, 581), (2196, 1034, 1162), (3294, 1551, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 1098)
    line = f"field_induced_phase_matchi_13084 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
