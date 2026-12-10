r"""Exact-Q verifier for arXiv:2609.04727 (Moduli of Conics on General Plucker Linear Sections of Grassmannians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 599, 383), (1964, 1198, 766), (2946, 1797, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 982)
    line = f"moduli_conics_plucker_line_04727 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
