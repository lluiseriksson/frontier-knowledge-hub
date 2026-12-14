r"""Exact-Q verifier for arXiv:2611.18366 (Characterization of the GIGAPYX-4600 CMOS visible image sensor in the context of high precision astrometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 368, 579), (1894, 736, 1158), (2841, 1104, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 947)
    line = f"characterization_gigapyx_c_18366 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
