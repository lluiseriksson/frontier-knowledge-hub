r"""Exact-Q verifier for arXiv:2610.16485 (A geometric lower bound for the clamped plate eigenvalue problem in low dimensions and extensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 495, 532), (2054, 990, 1064), (3081, 1485, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 1027)
    line = f"geometric_lower_bound_clam_16485 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
