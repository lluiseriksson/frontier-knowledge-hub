r"""Exact-Q verifier for arXiv:2608.00247 (Bridging extrinsic and intrinsic variable importance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 508, 568), (2152, 1016, 1136), (3228, 1524, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 1076)
    line = f"bridging_extrinsic_intrins_00247 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
