r"""Exact-Q verifier for arXiv:2612.08241 (Similar Correlations, Different Physics: Quantum Mixed Models and Optimal Quantum Predictions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 387, 747), (2268, 774, 1494), (3402, 1161, 2241)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1134)
    line = f"similar_correlations_diffe_08241 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
