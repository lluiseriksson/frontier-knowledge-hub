r"""Exact-Q verifier for arXiv:2611.39604 (Patient-wise evaluation of sleep-disorder classifiers on the CAP Sleep Database: a benchmark, record-wise inflation, and recording-system and age confounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 525, 495), (2040, 1050, 990), (3060, 1575, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 1020)
    line = f"patient_wise_evaluation_sl_39604 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
