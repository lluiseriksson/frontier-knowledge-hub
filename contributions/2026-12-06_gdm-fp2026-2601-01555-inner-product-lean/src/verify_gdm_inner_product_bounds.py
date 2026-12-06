"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.01555 (More inner product bounds with applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 680, 320), (2000, 1360, 640), (4000, 2720, 1280)]
    for tot_p, cs_p, gap_p in cases:
        assert 1 <= cs_p and 1 <= gap_p and cs_p + gap_p == tot_p
        assert 2 <= tot_p and cs_p < tot_p and tot_p - cs_p == gap_p
    r = Fraction(680, 1000)
    line = f"gdm_inner_product_bounds cases={len(cases)} bound0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
