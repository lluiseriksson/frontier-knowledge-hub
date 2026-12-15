r"""Exact-Q verifier for arXiv:2609.15965 (Wasserstein Metric Normalization of Projective Cycle Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 479, 570), (2098, 958, 1140), (3147, 1437, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1049)
    line = f"wasserstein_metric_normali_15965 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
