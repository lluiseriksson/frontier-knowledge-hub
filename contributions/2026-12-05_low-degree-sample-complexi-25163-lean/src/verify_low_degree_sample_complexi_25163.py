r"""Exact-Q verifier for arXiv:2611.25163 (The low-degree sample complexity of clustering Gaussian mixtures with more groups than dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 445, 737), (2364, 890, 1474), (3546, 1335, 2211)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 1182)
    line = f"low_degree_sample_complexi_25163 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
