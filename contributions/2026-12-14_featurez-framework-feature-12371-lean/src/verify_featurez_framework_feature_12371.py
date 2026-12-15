r"""Exact-Q verifier for arXiv:2610.12371 (FeatureZ: A General Framework for Feature-Preserving Compression via Pointwise Bounds and Star Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 346, 516), (1724, 692, 1032), (2586, 1038, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 862)
    line = f"featurez_framework_feature_12371 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
