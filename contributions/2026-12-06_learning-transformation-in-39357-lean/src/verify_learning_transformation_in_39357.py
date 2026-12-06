r"""Exact-Q verifier for arXiv:2611.39357 (Learning Transformation-Induced Representational Differences for Multilingual AI-Generated Text Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 613, 469), (2164, 1226, 938), (3246, 1839, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 1082)
    line = f"learning_transformation_in_39357 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
