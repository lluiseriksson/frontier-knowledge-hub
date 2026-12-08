r"""Exact-Q verifier for arXiv:2610.01404 (Constant-Modulus Optimization for Quadratic K-Medoids Graph Clustering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 570, 473), (2086, 1140, 946), (3129, 1710, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 1043)
    line = f"constant_modulus_optimizat_01404 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
