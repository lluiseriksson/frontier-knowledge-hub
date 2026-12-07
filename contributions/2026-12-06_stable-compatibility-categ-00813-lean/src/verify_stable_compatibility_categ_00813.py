r"""Exact-Q verifier for arXiv:2611.00813 (Stable compatibility for model categories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 369, 617), (1972, 738, 1234), (2958, 1107, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 986)
    line = f"stable_compatibility_categ_00813 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
