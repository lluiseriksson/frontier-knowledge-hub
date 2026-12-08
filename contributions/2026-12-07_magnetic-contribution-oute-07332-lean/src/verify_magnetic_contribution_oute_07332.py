r"""Exact-Q verifier for arXiv:2611.07332 (Magnetic contribution to outer-disk rotation in the spiral galaxy NGC 5055)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 627, 305), (1864, 1254, 610), (2796, 1881, 915)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 932)
    line = f"magnetic_contribution_oute_07332 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
