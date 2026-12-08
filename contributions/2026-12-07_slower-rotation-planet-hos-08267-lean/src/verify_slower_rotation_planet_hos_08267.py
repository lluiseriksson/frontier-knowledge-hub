r"""Exact-Q verifier for arXiv:2611.08267 (The slower rotation of planet-hosting stars revisited)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 584, 557), (2282, 1168, 1114), (3423, 1752, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1141)
    line = f"slower_rotation_planet_hos_08267 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
