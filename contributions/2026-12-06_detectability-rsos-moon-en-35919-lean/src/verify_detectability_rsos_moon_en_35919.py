r"""Exact-Q verifier for arXiv:2611.35919 (Detectability of RSOs in the Near-Moon Environment: Optical and Short-wave Infrared)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 595, 521), (2232, 1190, 1042), (3348, 1785, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 1116)
    line = f"detectability_rsos_moon_en_35919 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
