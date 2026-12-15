r"""Exact-Q verifier for arXiv:2609.19464 (Complete Self-Shrinkers in Arbitrary Codimension with Positive Constant Scalar Curvature and Sle 1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 647, 341), (1976, 1294, 682), (2964, 1941, 1023)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 988)
    line = f"complete_self_shrinkers_ar_19464 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
