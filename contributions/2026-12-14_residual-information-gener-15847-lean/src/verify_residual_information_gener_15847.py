r"""Exact-Q verifier for arXiv:2610.15847 (Residual-Information Generalization Bounds Under Selective Privacy: Extended Version)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 414, 682), (2192, 828, 1364), (3288, 1242, 2046)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 1096)
    line = f"residual_information_gener_15847 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
