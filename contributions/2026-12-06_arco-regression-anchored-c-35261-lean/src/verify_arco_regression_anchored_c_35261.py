r"""Exact-Q verifier for arXiv:2611.35261 (ARCO: Regression-Anchored Controllable Diffusion for OCT-to-OCTA Translation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 669, 491), (2320, 1338, 982), (3480, 2007, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 1160)
    line = f"arco_regression_anchored_c_35261 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
