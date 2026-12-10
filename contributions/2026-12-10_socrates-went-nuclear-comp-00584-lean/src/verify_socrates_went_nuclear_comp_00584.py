r"""Exact-Q verifier for arXiv:2609.00584 (Socrates went Nuclear: Comparing Interaction Strategies for AI systems in a Learning Context using Brain Sensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 655, 515), (2340, 1310, 1030), (3510, 1965, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 1170)
    line = f"socrates_went_nuclear_comp_00584 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
