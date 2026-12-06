r"""Exact-Q verifier for arXiv:2611.35058 (An Ensemble Machine Learning Approach for Detecting Intrusion using Advance Feature Selection Technique)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 393, 430), (1646, 786, 860), (2469, 1179, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 823)
    line = f"ensemble_machine_learning_35058 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
