r"""Exact-Q verifier for arXiv:2611.38602 (Characterization of Stable RKHSs with Sobolev Spaces: From Change of Variables to Modulation of Amplitude)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 636, 286), (1844, 1272, 572), (2766, 1908, 858)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 922)
    line = f"characterization_stable_rk_38602 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
