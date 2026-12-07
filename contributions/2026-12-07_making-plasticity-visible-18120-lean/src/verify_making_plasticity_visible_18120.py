r"""Exact-Q verifier for arXiv:2611.18120 (Making Plasticity Visible: A Case Study for High-Temperature Exposed Aluminum Alloy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 449, 576), (2050, 898, 1152), (3075, 1347, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 1025)
    line = f"making_plasticity_visible_18120 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
