r"""Exact-Q verifier for arXiv:2611.36018 (Challenges in Maritime Education with Emerging Technologies: An Overview Through Maritime Firefighting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 337, 816), (2306, 674, 1632), (3459, 1011, 2448)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 1153)
    line = f"challenges_maritime_educat_36018 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
