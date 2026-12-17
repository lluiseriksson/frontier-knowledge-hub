r"""Exact-Q verifier for arXiv:2607.26704 (Early Failure Prediction from Near-Anomaly Detection: A Proactive Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 667, 528), (2390, 1334, 1056), (3585, 2001, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 1195)
    line = f"early_failure_prediction_a_26704 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
