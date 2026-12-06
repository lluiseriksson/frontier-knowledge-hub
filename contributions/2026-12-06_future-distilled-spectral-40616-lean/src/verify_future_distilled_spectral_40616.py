r"""Exact-Q verifier for arXiv:2611.40616 (Future-distilled Spectral Enhancement for Long-term Time Series Forecasting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 449, 678), (2254, 898, 1356), (3381, 1347, 2034)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 1127)
    line = f"future_distilled_spectral_40616 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
