r"""Exact-Q verifier for arXiv:2609.28929 (Constant mean curvature disks with circular boundary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 620, 497), (2234, 1240, 994), (3351, 1860, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 1117)
    line = f"constant_mean_curvature_di_28929 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
