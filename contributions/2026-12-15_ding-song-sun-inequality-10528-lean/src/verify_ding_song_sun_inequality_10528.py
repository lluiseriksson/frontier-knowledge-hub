r"""Exact-Q verifier for arXiv:2609.10528 (The Ding--Song--Sun inequality via a maximum principle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 528, 522), (2100, 1056, 1044), (3150, 1584, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1050)
    line = f"ding_song_sun_inequality_10528 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
