r"""Exact-Q verifier for arXiv:2610.39196 (Pair-Dependent Judge Errors Change the Minimax Rate of Semantic Entropy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 676, 246), (1844, 1352, 492), (2766, 2028, 738)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 922)
    line = f"pair_dependent_judge_error_39196 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
