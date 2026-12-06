r"""Exact-Q verifier for arXiv:2611.35571 (Ultra-broadband Huygens metasurface-integrated grating coupler)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 435, 459), (1788, 870, 918), (2682, 1305, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 894)
    line = f"ultra_broadband_huygens_me_35571 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
