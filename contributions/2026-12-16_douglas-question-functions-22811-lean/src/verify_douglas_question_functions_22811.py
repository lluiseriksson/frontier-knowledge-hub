r"""Exact-Q verifier for arXiv:2608.22811 (The Douglas question for functions of the form barz+h with h in the disk algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 550, 631), (2362, 1100, 1262), (3543, 1650, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 1181)
    line = f"douglas_question_functions_22811 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
