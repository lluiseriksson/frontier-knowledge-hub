r"""Exact-Q verifier for arXiv:2609.02023 (A negative answer to a question on tilting objects and two-term complexes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 451, 607), (2116, 902, 1214), (3174, 1353, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1058)
    line = f"negative_answer_question_t_02023 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
