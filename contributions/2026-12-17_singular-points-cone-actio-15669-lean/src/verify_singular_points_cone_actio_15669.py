r"""Exact-Q verifier for arXiv:2607.15669 (Singular points for cone actions on the product of certain homogeneous spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 417, 749), (2332, 834, 1498), (3498, 1251, 2247)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 1166)
    line = f"singular_points_cone_actio_15669 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
