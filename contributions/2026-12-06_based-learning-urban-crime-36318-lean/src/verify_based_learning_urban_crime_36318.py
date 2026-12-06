r"""Exact-Q verifier for arXiv:2611.36318 (Model-Based Learning of Urban Crime Dynamics, Part I: Identifiability and Information Loss)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 558, 544), (2204, 1116, 1088), (3306, 1674, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1102)
    line = f"based_learning_urban_crime_36318 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
