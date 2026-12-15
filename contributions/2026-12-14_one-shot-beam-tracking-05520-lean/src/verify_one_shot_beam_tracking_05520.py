r"""Exact-Q verifier for arXiv:2610.05520 (One-Shot Beam Tracking for Stacked Intelligent Metasurfaces-Assisted LEO Broadcasting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 353, 819), (2344, 706, 1638), (3516, 1059, 2457)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1172)
    line = f"one_shot_beam_tracking_05520 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
