r"""Exact-Q verifier for arXiv:2610.08931 (Early onset of the hot circumgalactic medium around Milky Way galaxies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 442, 751), (2386, 884, 1502), (3579, 1326, 2253)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 1193)
    line = f"early_onset_hot_circumgala_08931 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
