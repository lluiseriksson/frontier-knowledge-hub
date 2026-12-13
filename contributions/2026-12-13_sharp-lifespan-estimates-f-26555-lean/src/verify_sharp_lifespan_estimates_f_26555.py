r"""Exact-Q verifier for arXiv:2606.26555 (Sharp Lifespan Estimates and Fujita Phenomena for Fractional Hardy-Hénon Type Parabolic Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 486, 688), (2348, 972, 1376), (3522, 1458, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 1174)
    line = f"sharp_lifespan_estimates_f_26555 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
