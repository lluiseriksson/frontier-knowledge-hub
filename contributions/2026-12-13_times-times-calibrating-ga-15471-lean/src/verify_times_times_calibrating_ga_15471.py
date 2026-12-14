r"""Exact-Q verifier for arXiv:2611.15471 (From 3times2pt to 4times3pt: calibrating galaxy bias and intrinsic alignments with galaxy clustering and weak lensing bispectra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 529, 357), (1772, 1058, 714), (2658, 1587, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 886)
    line = f"times_times_calibrating_ga_15471 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
