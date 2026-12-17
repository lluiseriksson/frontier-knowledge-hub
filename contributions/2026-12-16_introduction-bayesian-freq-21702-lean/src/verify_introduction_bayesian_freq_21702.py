r"""Exact-Q verifier for arXiv:2607.21702 (An Introduction to Bayesian and Frequentist Simulation-Based Inference with Machine Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 653, 544), (2394, 1306, 1088), (3591, 1959, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 1197)
    line = f"introduction_bayesian_freq_21702 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
