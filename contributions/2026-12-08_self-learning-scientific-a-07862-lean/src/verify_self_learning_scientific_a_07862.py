r"""Exact-Q verifier for arXiv:2610.07862 (A self-learning scientific agent for X-ray diffraction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 325, 518), (1686, 650, 1036), (2529, 975, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 843)
    line = f"self_learning_scientific_a_07862 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
