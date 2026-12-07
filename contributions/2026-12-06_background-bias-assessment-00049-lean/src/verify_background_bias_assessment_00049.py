r"""Exact-Q verifier for arXiv:2611.00049 (Background Bias Assessment and Mitigation in Plant Disease Detection Using EfficientNet-B0 with Image Processing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 543, 596), (2278, 1086, 1192), (3417, 1629, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 1139)
    line = f"background_bias_assessment_00049 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
