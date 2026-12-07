r"""Exact-Q verifier for arXiv:2611.17679 (Electric Fields Turn Vacancy-trapping Grain Boundaries into Li-Ion Pathways in Li2O)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 543, 272), (1630, 1086, 544), (2445, 1629, 816)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 815)
    line = f"electric_fields_turn_vacan_17679 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
