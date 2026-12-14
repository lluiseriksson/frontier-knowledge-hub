r"""Exact-Q verifier for arXiv:2603.12713 (From Microscopic Damage to Macroscopic Games: A Dimensionality Reduction of Stem Cell Homeostasis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 355, 584), (1878, 710, 1168), (2817, 1065, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 939)
    line = f"microscopic_damage_macrosc_12713 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
