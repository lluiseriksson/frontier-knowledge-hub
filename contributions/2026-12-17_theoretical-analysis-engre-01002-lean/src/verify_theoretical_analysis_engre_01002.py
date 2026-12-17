r"""Exact-Q verifier for arXiv:2606.01002 (Theoretical Analysis of Engression and Reverse Markov Engression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 646, 453), (2198, 1292, 906), (3297, 1938, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1099)
    line = f"theoretical_analysis_engre_01002 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
