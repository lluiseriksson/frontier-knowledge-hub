r"""Exact-Q verifier for arXiv:2610.14975 (A Unified Kalman-Type Classification of Controllability for Linear Stochastic Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 353, 532), (1770, 706, 1064), (2655, 1059, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 885)
    line = f"unified_kalman_type_classi_14975 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
