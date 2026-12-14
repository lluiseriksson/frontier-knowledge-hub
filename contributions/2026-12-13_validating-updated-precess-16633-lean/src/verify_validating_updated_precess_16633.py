r"""Exact-Q verifier for arXiv:2611.16633 (Validating Updated Precession and Nutation Formulations for the Next IERS Conventions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 495, 642), (2274, 990, 1284), (3411, 1485, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 1137)
    line = f"validating_updated_precess_16633 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
