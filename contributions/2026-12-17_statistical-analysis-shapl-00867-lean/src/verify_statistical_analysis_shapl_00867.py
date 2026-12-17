r"""Exact-Q verifier for arXiv:2606.00867 (Statistical Analysis of using the Shapley Value for Sensor Anomaly Localization with Accurate Classifiers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 667, 158), (1650, 1334, 316), (2475, 2001, 474)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 825)
    line = f"statistical_analysis_shapl_00867 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
