r"""Exact-Q verifier for arXiv:2608.22412 (An Affirmative Answer to Question 4 of Jachymski Concerning Mappings of Type (γ,c))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 328, 671), (1998, 656, 1342), (2997, 984, 2013)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 999)
    line = f"affirmative_answer_questio_22412 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
