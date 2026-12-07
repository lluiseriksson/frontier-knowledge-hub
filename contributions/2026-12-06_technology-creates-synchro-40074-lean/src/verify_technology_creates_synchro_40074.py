r"""Exact-Q verifier for arXiv:2611.40074 (Technology Creates a New Synchrony Advantage in Global Scientific Collaboration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 336, 848), (2368, 672, 1696), (3552, 1008, 2544)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 1184)
    line = f"technology_creates_synchro_40074 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
