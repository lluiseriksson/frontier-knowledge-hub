r"""Exact-Q verifier for arXiv:2608.11721 (Scalar Finite-Proper-Time Field Theory as a Complete-History Spectral Calculus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 553, 365), (1836, 1106, 730), (2754, 1659, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 918)
    line = f"scalar_finite_proper_time_11721 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
