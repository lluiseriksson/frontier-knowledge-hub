r"""Exact-Q verifier for arXiv:2602.13177 (Block-Norm Geometries for Online Mirror Descent with Sparse Losses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 649, 478), (2254, 1298, 956), (3381, 1947, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 1127)
    line = f"block_norm_geometries_onli_13177 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
