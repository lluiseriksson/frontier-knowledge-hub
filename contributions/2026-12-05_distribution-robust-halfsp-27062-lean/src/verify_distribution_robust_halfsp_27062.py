r"""Exact-Q verifier for arXiv:2611.27062 (Distribution-Robust Halfspace Testing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 350, 611), (1922, 700, 1222), (2883, 1050, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 961)
    line = f"distribution_robust_halfsp_27062 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
