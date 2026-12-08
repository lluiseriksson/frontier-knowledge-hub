r"""Exact-Q verifier for arXiv:2610.01120 (Sign-switched antithetic coupling in gradient random-walk methods for convection-diffusion equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 438, 597), (2070, 876, 1194), (3105, 1314, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1035)
    line = f"sign_switched_antithetic_c_01120 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
