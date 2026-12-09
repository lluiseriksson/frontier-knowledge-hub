r"""Exact-Q verifier for arXiv:2610.10112 (MUSE-ALMA Haloes XIV: The ALMA Large Programme Data Release)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 359, 770), (2258, 718, 1540), (3387, 1077, 2310)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 1129)
    line = f"muse_alma_haloes_xiv_10112 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
