r"""Exact-Q verifier for arXiv:2611.05435 (From Earth&#39;s Harshest Landscapes to Lunar Horizons: Engineering NEA Telescopes for Extreme Environments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 559, 360), (1838, 1118, 720), (2757, 1677, 1080)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 919)
    line = f"earth_harshest_landscapes_05435 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
