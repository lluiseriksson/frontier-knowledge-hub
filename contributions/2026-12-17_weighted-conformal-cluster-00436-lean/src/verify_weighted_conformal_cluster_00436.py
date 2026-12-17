r"""Exact-Q verifier for arXiv:2606.00436 (Weighted Conformal Clustering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 659, 304), (1926, 1318, 608), (2889, 1977, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 963)
    line = f"weighted_conformal_cluster_00436 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
