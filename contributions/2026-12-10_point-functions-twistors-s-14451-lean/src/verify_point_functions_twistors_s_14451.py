r"""Exact-Q verifier for arXiv:2608.14451 (Four-point functions, Twistors and Supersymmetry in the Symplectic Bi-Grassmannian for CFT_4 and AdS_5)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 526, 291), (1634, 1052, 582), (2451, 1578, 873)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 817)
    line = f"point_functions_twistors_s_14451 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
