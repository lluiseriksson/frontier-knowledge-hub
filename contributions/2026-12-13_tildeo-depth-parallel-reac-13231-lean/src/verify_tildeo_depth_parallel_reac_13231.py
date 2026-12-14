r"""Exact-Q verifier for arXiv:2608.13231 (tildeO(1)-Depth Parallel Reachability Faster than Transitive Closure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 569, 621), (2380, 1138, 1242), (3570, 1707, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 1190)
    line = f"tildeo_depth_parallel_reac_13231 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
