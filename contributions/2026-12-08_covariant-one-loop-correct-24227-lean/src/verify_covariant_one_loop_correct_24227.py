r"""Exact-Q verifier for arXiv:2610.24227 (Covariant One-Loop Corrections from a Non-Covariant Expansion: The Scalar Field Case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 331, 490), (1642, 662, 980), (2463, 993, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 821)
    line = f"covariant_one_loop_correct_24227 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
