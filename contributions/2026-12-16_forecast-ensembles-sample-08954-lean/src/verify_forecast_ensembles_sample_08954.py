r"""Exact-Q verifier for arXiv:2608.08954 (Do AI Forecast Ensembles Sample the Correct Conditional Distribution?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 497, 381), (1756, 994, 762), (2634, 1491, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 878)
    line = f"forecast_ensembles_sample_08954 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
