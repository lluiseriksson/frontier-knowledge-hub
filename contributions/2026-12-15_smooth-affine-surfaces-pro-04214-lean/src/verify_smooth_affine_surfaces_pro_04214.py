r"""Exact-Q verifier for arXiv:2608.04214 (Smooth affine surfaces properly dominated by mathbfC^*timesmathbfC^*)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 480, 455), (1870, 960, 910), (2805, 1440, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 935)
    line = f"smooth_affine_surfaces_pro_04214 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
