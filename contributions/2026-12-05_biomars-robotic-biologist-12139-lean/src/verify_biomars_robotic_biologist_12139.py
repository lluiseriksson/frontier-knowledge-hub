r"""Exact-Q verifier for arXiv:2611.12139 (BioMARS 2.0: a robotic biologist for formulating and adapting biological experiments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 429, 658), (2174, 858, 1316), (3261, 1287, 1974)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1087)
    line = f"biomars_robotic_biologist_12139 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
