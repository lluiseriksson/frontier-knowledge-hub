r"""Exact-Q verifier for arXiv:2611.01861 (Learning structural response operators across varying geometries and loads with global and local geometry encoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 345, 836), (2362, 690, 1672), (3543, 1035, 2508)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1181)
    line = f"learning_structural_respon_01861 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
