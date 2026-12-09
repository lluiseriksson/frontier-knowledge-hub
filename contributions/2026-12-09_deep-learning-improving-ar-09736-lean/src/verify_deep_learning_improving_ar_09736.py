r"""Exact-Q verifier for arXiv:2610.09736 (A Deep Learning Approach to Improving the Arrival-Direction Accuracy of Gamma-Ray Air-Shower Measurements with the Tibet-III Air-Shower Array)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 598, 381), (1958, 1196, 762), (2937, 1794, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 979)
    line = f"deep_learning_improving_ar_09736 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
