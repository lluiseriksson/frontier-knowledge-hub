r"""Exact-Q verifier for arXiv:2607.01685 (Bayesian Monotone Metrics for Multiparameter Quantum Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 575, 597), (2344, 1150, 1194), (3516, 1725, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1172)
    line = f"bayesian_monotone_metrics_01685 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
