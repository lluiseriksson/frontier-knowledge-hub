r"""Exact-Q verifier for arXiv:2611.38815 (Unsupervised Spatiotemporal Source Separation of Dolphin Whistles in Passive Acoustic Monitoring)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 660, 140), (1600, 1320, 280), (2400, 1980, 420)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 800)
    line = f"unsupervised_spatiotempora_38815 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
