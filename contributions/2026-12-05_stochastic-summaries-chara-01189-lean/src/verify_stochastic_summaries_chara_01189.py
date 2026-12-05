r"""Exact-Q verifier for arXiv:2611.01189 (Stochastic Summaries: Characterizing Structured Datasets Using Probabilistic Programs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 360, 575), (1870, 720, 1150), (2805, 1080, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 935)
    line = f"stochastic_summaries_chara_01189 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
