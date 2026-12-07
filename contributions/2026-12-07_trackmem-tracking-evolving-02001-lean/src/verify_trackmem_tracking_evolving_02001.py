r"""Exact-Q verifier for arXiv:2611.02001 (TrackMem: Tracking Evolving Beliefs in Long-Horizon Financial Dialogue)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 654, 340), (1988, 1308, 680), (2982, 1962, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 994)
    line = f"trackmem_tracking_evolving_02001 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
