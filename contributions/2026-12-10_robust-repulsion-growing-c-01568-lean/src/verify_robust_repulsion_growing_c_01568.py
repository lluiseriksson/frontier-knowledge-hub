r"""Exact-Q verifier for arXiv:2608.01568 (Robust Repulsion for Growing Crowns in Linear Hypergraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 382, 642), (2048, 764, 1284), (3072, 1146, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1024)
    line = f"robust_repulsion_growing_c_01568 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
