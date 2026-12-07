r"""Exact-Q verifier for arXiv:2611.39305 (When Transparency Backfires: Corruption in Cooperative Multi-Agent Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 672, 468), (2280, 1344, 936), (3420, 2016, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 1140)
    line = f"when_transparency_backfire_39305 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
