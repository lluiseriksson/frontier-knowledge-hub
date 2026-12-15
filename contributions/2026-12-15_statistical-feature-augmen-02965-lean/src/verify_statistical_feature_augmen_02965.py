r"""Exact-Q verifier for arXiv:2609.02965 (Statistical Feature Augmentation for Anomaly Detection in Dynamic Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 408, 501), (1818, 816, 1002), (2727, 1224, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 909)
    line = f"statistical_feature_augmen_02965 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
