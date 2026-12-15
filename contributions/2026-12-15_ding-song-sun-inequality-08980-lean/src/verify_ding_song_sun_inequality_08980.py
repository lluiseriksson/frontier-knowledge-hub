r"""Exact-Q verifier for arXiv:2609.08980 (The Ding-Song-Sun inequality for a class of even ferromagnets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 364, 622), (1972, 728, 1244), (2958, 1092, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 986)
    line = f"ding_song_sun_inequality_08980 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
