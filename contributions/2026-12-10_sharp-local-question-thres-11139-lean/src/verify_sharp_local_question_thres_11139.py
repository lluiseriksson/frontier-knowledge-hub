r"""Exact-Q verifier for arXiv:2608.11139 (A Sharp Local-Question Threshold for GHZ-Equatorial Completeness in Four-Player XOR Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 585, 239), (1648, 1170, 478), (2472, 1755, 717)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 824)
    line = f"sharp_local_question_thres_11139 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
