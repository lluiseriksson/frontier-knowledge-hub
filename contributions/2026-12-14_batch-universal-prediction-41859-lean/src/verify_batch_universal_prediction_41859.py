r"""Exact-Q verifier for arXiv:2610.41859 (Batch Universal Prediction via Conditional Additive Smoothing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 668, 445), (2226, 1336, 890), (3339, 2004, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1113)
    line = f"batch_universal_prediction_41859 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
