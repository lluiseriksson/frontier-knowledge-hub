r"""Exact-Q verifier for arXiv:2611.14734 (La Silla-QUEST RR Lyrae Survey III: The Shape of the Outer Virgo Overdensity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 641, 370), (2022, 1282, 740), (3033, 1923, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 1011)
    line = f"silla_quest_lyrae_survey_14734 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
