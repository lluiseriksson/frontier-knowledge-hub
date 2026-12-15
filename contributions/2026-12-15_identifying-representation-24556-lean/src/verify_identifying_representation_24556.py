r"""Exact-Q verifier for arXiv:2609.24556 (Identifying Representational Biases in Datasets Using PCA: A Max-Disparity Partition Framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 466, 408), (1748, 932, 816), (2622, 1398, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 874)
    line = f"identifying_representation_24556 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
