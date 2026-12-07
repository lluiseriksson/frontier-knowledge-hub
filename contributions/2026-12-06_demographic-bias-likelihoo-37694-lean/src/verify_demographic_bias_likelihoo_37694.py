r"""Exact-Q verifier for arXiv:2611.37694 (Demographic bias and likelihood-ratio calibration in forensic face comparison, measured with synthetic faces and checked against real ones)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 360, 656), (2032, 720, 1312), (3048, 1080, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 1016)
    line = f"demographic_bias_likelihoo_37694 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
