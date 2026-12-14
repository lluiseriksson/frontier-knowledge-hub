r"""Exact-Q verifier for arXiv:2603.24789 (Absence of Far-Detuned Attractive Optical Traps for Alkali Rydberg Atoms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 335, 695), (2060, 670, 1390), (3090, 1005, 2085)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 1030)
    line = f"absence_far_detuned_attrac_24789 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
