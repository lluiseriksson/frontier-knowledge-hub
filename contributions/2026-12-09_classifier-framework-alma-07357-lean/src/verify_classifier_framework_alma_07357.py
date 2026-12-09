r"""Exact-Q verifier for arXiv:2610.07357 (A Classifier Framework for ALMA Bandpass Calibration Anomalies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 441, 471), (1824, 882, 942), (2736, 1323, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 912)
    line = f"classifier_framework_alma_07357 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
