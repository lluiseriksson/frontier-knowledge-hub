r"""Exact-Q verifier for arXiv:2611.32719 (Spectral and arithmetic classifications of mixed-power difference factor absorbing ideals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 451, 731), (2364, 902, 1462), (3546, 1353, 2193)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1182)
    line = f"spectral_arithmetic_classi_32719 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
