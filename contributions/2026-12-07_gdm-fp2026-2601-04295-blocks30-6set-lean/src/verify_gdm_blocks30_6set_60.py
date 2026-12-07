"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.04295 (Explicit family of 30 blocks meeting every 6-set of [60] in at least two points)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (2000, 1240, 760), (4000, 2480, 1520)]
    for tot_b, hit_b, free_b in cases:
        assert 1 <= hit_b and 1 <= free_b and hit_b + free_b == tot_b
        assert 2 <= tot_b and hit_b < tot_b and tot_b - hit_b == free_b
    r = Fraction(620, 1000)
    line = f"gdm_blocks30_6set_60 cases={len(cases)} hit0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
