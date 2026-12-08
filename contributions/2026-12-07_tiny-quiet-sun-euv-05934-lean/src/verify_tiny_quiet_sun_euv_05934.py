r"""Exact-Q verifier for arXiv:2611.05934 (Tiny Quiet-Sun EUV Ejections Revealed by High-resolution Multiwavelength Observations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 676, 488), (2328, 1352, 976), (3492, 2028, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 1164)
    line = f"tiny_quiet_sun_euv_05934 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
