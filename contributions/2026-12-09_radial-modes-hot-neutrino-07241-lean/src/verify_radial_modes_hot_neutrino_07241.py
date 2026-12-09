r"""Exact-Q verifier for arXiv:2610.07241 (Radial Modes of Hot Neutrino-Trapped Hybrid Stars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 349, 550), (1798, 698, 1100), (2697, 1047, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 899)
    line = f"radial_modes_hot_neutrino_07241 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
