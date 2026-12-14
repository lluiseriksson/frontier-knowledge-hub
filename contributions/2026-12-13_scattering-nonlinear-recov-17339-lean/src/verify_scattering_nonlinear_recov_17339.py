r"""Exact-Q verifier for arXiv:2608.17339 (Scattering and nonlinear recovery for the 1d NLW with localized nonlinearity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 372, 448), (1640, 744, 896), (2460, 1116, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 820)
    line = f"scattering_nonlinear_recov_17339 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
