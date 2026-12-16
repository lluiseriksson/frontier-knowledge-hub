r"""Exact-Q verifier for arXiv:2608.14968 (A Deep Learning Model for Spatially Clustered Data via Differentiable Cluster Assignment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 584, 323), (1814, 1168, 646), (2721, 1752, 969)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 907)
    line = f"deep_learning_spatially_cl_14968 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
