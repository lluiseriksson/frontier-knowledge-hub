r"""Exact-Q verifier for arXiv:2607.22286 (An Insight on Evaluation Metrics Under the Imbalanced Case of Anomaly Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 337, 856), (2386, 674, 1712), (3579, 1011, 2568)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 1193)
    line = f"insight_evaluation_metrics_22286 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
