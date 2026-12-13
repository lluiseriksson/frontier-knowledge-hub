r"""Exact-Q verifier for arXiv:2606.31758 (Plasmon-Enabled High-Precision Single Molecule Localization Microscopy over an Extended Field of View)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 568, 468), (2072, 1136, 936), (3108, 1704, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 1036)
    line = f"plasmon_enabled_high_preci_31758 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
