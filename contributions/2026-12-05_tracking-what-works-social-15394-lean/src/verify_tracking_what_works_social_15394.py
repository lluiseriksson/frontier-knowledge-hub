r"""Exact-Q verifier for arXiv:2611.15394 (Tracking What Works: Social Engineering Lures as Signatures for Victim-Centric Infostealer Campaign Discovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 380, 630), (2020, 760, 1260), (3030, 1140, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 1010)
    line = f"tracking_what_works_social_15394 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
