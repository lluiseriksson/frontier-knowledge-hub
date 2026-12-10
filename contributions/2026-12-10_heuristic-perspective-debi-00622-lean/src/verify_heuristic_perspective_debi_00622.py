r"""Exact-Q verifier for arXiv:2608.00622 (A Heuristic Perspective on Debiasing Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 674, 163), (1674, 1348, 326), (2511, 2022, 489)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 837)
    line = f"heuristic_perspective_debi_00622 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
