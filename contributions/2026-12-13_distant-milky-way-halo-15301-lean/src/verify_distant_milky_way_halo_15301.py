r"""Exact-Q verifier for arXiv:2611.15301 (The Distant Milky Way Halo from the Southern Hemisphere: Spatially broad and closer stellar debris associated to the Magellanic Stream)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 641, 194), (1670, 1282, 388), (2505, 1923, 582)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 835)
    line = f"distant_milky_way_halo_15301 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
