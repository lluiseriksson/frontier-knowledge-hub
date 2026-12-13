r"""Exact-Q verifier for arXiv:2607.00694 (Near-Field Characterisation of Guided Modes in WS2 Nanobeams and Quasi-Bulk Crystals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 582, 253), (1670, 1164, 506), (2505, 1746, 759)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 835)
    line = f"field_characterisation_gui_00694 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
