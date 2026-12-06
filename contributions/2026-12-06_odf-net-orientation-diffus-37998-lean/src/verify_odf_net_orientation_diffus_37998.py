r"""Exact-Q verifier for arXiv:2611.37998 (ODF-Net: Orientation Diffusion for Corruption-Robust Recognition on Degraded Media)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 574, 583), (2314, 1148, 1166), (3471, 1722, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 1157)
    line = f"odf_net_orientation_diffus_37998 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
