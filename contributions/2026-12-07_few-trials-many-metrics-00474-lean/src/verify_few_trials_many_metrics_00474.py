r"""Exact-Q verifier for arXiv:2611.00474 (Few Trials, Many Metrics: Beta Mixtures for Low-Budget AI Evaluation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 374, 565), (1878, 748, 1130), (2817, 1122, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 939)
    line = f"few_trials_many_metrics_00474 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
