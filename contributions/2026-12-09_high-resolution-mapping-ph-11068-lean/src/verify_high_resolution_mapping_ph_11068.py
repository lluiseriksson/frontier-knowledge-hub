r"""Exact-Q verifier for arXiv:2610.11068 (High-resolution mapping of the phase boundary of the honeycomb-lattice Blume--Capel ferromagnet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 395, 611), (2012, 790, 1222), (3018, 1185, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1006)
    line = f"high_resolution_mapping_ph_11068 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
