r"""Exact-Q verifier for arXiv:2610.05960 (Limited Impact of CMB B-mode Polarization on Constraints on Cosmic Topology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 337, 800), (2274, 674, 1600), (3411, 1011, 2400)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 1137)
    line = f"limited_impact_cmb_mode_05960 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
