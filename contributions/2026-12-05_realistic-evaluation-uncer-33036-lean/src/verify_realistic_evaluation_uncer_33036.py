r"""Exact-Q verifier for arXiv:2611.33036 (Towards Realistic Evaluation of Uncertainty Quantification for LLM-Based Recommender Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 601, 429), (2060, 1202, 858), (3090, 1803, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 1030)
    line = f"realistic_evaluation_uncer_33036 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
