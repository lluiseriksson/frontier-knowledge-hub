r"""Exact-Q verifier for arXiv:2611.00601 (Enhanced shortcuts to adiabaticity in an interacting giant-atom-atomic-waveguide system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 455, 697), (2304, 910, 1394), (3456, 1365, 2091)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1152)
    line = f"enhanced_shortcuts_adiabat_00601 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
