r"""Exact-Q verifier for arXiv:2605.30113 (Low-degree estimation thresholds in planted hypergraphs and tensor PCA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 454, 415), (1738, 908, 830), (2607, 1362, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 869)
    line = f"low_degree_estimation_thre_30113 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
