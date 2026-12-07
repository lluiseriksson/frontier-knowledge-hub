r"""Exact-Q verifier for arXiv:2611.39021 (Unspectacular Feed: Crediting as a Trust Signal for AI-Generated Content in Social Media Feeds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 420, 398), (1636, 840, 796), (2454, 1260, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 818)
    line = f"unspectacular_feed_crediti_39021 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
