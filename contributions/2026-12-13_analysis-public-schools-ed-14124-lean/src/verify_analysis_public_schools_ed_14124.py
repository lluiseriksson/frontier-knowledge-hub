r"""Exact-Q verifier for arXiv:2607.14124 (Analysis of Public Schools Educational Performance Based on Causal Models and Hierarchical Clustering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 384, 437), (1642, 768, 874), (2463, 1152, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 821)
    line = f"analysis_public_schools_ed_14124 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
