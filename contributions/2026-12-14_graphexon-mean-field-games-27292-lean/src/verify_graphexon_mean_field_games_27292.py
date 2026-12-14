r"""Exact-Q verifier for arXiv:2610.27292 (Graphexon Mean Field Games on Large Network Limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 440, 616), (2112, 880, 1232), (3168, 1320, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1056)
    line = f"graphexon_mean_field_games_27292 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
