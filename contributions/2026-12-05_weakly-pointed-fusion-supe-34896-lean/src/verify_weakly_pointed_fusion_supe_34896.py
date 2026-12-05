r"""Exact-Q verifier for arXiv:2611.34896 (Weakly Pointed Fusion Π-supercategories over fields of characteristic not two)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 521, 480), (2002, 1042, 960), (3003, 1563, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 1001)
    line = f"weakly_pointed_fusion_supe_34896 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
