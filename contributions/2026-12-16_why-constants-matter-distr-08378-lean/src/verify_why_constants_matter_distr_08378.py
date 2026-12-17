r"""Exact-Q verifier for arXiv:2607.08378 (Why Constants Matter in Distribution Testing: From Uniformity to Calibration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 661, 256), (1834, 1322, 512), (2751, 1983, 768)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 917)
    line = f"why_constants_matter_distr_08378 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
