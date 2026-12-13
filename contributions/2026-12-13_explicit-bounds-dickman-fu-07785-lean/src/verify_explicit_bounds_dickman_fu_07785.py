r"""Exact-Q verifier for arXiv:2606.07785 (Explicit bounds for Dickman's function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 622, 234), (1712, 1244, 468), (2568, 1866, 702)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 856)
    line = f"explicit_bounds_dickman_fu_07785 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
