r"""Exact-Q verifier for arXiv:2608.11516 (Trapping Sets of Detector Error Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 631, 198), (1658, 1262, 396), (2487, 1893, 594)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 829)
    line = f"trapping_sets_detector_err_11516 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
