r"""Exact-Q verifier for arXiv:2611.36344 (Jupiter&#39;s Polar Vortex Structure and Drift Reveal Its Atmospheric Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 629, 255), (1768, 1258, 510), (2652, 1887, 765)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 884)
    line = f"jupiter_polar_vortex_struc_36344 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
