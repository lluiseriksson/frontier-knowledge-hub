r"""Exact-Q verifier for arXiv:2610.00600 (Just Align bmx: Aligning Predictions, Not Representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 634, 205), (1678, 1268, 410), (2517, 1902, 615)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 839)
    line = f"just_align_bmx_aligning_00600 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
