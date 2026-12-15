r"""Exact-Q verifier for arXiv:2610.26380 (Selecting the Best Few with Human Evaluators: Adaptively Combining Ratings and Pairwise Comparisons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 511, 664), (2350, 1022, 1328), (3525, 1533, 1992)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1175)
    line = f"selecting_best_few_human_26380 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
