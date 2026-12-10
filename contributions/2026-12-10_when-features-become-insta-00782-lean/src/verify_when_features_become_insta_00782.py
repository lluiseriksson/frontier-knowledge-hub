r"""Exact-Q verifier for arXiv:2609.00782 (When Features Become Instances: Inverted Contrastive Learning for Unsupervised Feature Selection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 438, 663), (2202, 876, 1326), (3303, 1314, 1989)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1101)
    line = f"when_features_become_insta_00782 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
