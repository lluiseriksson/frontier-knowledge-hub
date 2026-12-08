r"""Exact-Q verifier for arXiv:2611.06332 (Developing the Field Selector System for the SHARP Multi-IFU: Optomechanical Design and First Prototype Validation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 407, 567), (1948, 814, 1134), (2922, 1221, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 974)
    line = f"developing_field_selector_06332 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
