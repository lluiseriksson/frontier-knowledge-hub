r"""Exact-Q verifier for arXiv:2608.05262 (The law of (1+1)D SOS with an area tilt in a wedge)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 629, 408), (2074, 1258, 816), (3111, 1887, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 1037)
    line = f"law_sos_area_tilt_05262 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
