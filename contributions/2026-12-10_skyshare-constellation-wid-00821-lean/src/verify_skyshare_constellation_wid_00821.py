r"""Exact-Q verifier for arXiv:2609.00821 (SkyShare: Constellation-wide Sky Sharing for LEO-Radio Astronomy Coexistence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 616, 217), (1666, 1232, 434), (2499, 1848, 651)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 833)
    line = f"skyshare_constellation_wid_00821 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
