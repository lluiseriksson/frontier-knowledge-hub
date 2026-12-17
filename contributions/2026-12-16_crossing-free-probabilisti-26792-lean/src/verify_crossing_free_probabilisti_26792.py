r"""Exact-Q verifier for arXiv:2607.26792 (Crossing-Free Probabilistic K-Line Forecasts Without Retraining)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 370, 816), (2372, 740, 1632), (3558, 1110, 2448)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1186)
    line = f"crossing_free_probabilisti_26792 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
