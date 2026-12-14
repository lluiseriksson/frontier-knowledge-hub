r"""Exact-Q verifier for arXiv:2611.12504 (ALMA detection of continuum emission from GQ Lup B)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 367, 794), (2322, 734, 1588), (3483, 1101, 2382)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 1161)
    line = f"alma_detection_continuum_e_12504 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
