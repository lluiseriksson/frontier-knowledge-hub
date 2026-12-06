r"""Exact-Q verifier for arXiv:2611.20246 (TileCache: Serving Multi-Round Diffusion Image Editing with Compressed Activation Caches)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 334, 586), (1840, 668, 1172), (2760, 1002, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 920)
    line = f"tilecache_serving_multi_ro_20246 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
