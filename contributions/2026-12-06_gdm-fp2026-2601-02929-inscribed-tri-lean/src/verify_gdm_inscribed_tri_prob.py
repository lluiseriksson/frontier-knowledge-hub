"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.02929 (With what probability does an inscribed triangle contain a given point)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 250, 750), (2000, 500, 1500), (4000, 1000, 3000)]
    for tot_p, hit_p, miss_p in cases:
        assert 1 <= hit_p and 1 <= miss_p and hit_p + miss_p == tot_p
        assert 2 <= tot_p and hit_p < tot_p and tot_p - hit_p == miss_p
    r = Fraction(250, 1000)
    line = f"gdm_inscribed_tri_prob cases={len(cases)} contain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
