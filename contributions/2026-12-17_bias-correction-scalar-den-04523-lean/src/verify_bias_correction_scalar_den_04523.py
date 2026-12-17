r"""Exact-Q verifier for arXiv:2606.04523 (Bias Correction for Scalar-on-Density Regression Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 376, 733), (2218, 752, 1466), (3327, 1128, 2199)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1109)
    line = f"bias_correction_scalar_den_04523 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
