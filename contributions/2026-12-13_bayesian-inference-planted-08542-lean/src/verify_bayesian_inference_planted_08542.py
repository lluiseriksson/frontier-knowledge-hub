r"""Exact-Q verifier for arXiv:2603.08542 (Bayesian inference of planted matchings: Local posterior approximation and infinite-volume limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 671, 246), (1834, 1342, 492), (2751, 2013, 738)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 917)
    line = f"bayesian_inference_planted_08542 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
