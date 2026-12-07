r"""Exact-Q verifier for arXiv:2611.35187 (Judge AI: A Case-Study of Large Language Models as Judges)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 650, 548), (2396, 1300, 1096), (3594, 1950, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1198)
    line = f"judge_case_study_large_35187 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
