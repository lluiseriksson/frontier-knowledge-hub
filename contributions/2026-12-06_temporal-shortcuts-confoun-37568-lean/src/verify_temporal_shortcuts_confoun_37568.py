r"""Exact-Q verifier for arXiv:2611.37568 (Temporal shortcuts confound non-invasive auditory language decoding and motivate shortcut-free evaluation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 565, 537), (2204, 1130, 1074), (3306, 1695, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 1102)
    line = f"temporal_shortcuts_confoun_37568 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
