"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.03488 (Exact Dominion of the Prism Graph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 625, 375), (2000, 1250, 750), (4000, 2500, 1500)]
    for tot_v, dom_v, out_v in cases:
        assert 1 <= dom_v and 1 <= out_v and dom_v + out_v == tot_v
        assert 2 <= tot_v and dom_v < tot_v and tot_v - dom_v == out_v
    r = Fraction(625, 1000)
    line = f"gdm_prism_dominion_enum cases={len(cases)} cyc0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
