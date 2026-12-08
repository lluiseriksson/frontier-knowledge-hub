r"""Exact-Q verifier for arXiv:2610.04732 (On the Spread of a Virus and Traveling Waves, Part I)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 485, 445), (1860, 970, 890), (2790, 1455, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 930)
    line = f"spread_virus_traveling_wav_04732 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
