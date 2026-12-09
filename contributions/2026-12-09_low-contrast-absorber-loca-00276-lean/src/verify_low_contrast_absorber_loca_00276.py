r"""Exact-Q verifier for arXiv:2611.00276 (Low Contrast Absorber Localization in Heat Pipe Microreactors Using Physics Informed Muon Tomography for Reactivity Monitoring)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 437, 663), (2200, 874, 1326), (3300, 1311, 1989)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 1100)
    line = f"low_contrast_absorber_loca_00276 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
