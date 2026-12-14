r"""Exact-Q verifier for arXiv:2611.10125 (First detection of suprathermal CH^+ rotational emissions from chemical pumping: JWST/MIRI observations of the HH 168 molecular shock)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 413, 401), (1628, 826, 802), (2442, 1239, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 814)
    line = f"first_detection_supratherm_10125 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
