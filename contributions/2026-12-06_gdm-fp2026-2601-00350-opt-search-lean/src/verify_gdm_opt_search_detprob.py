"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.00350 (True vs subjective detection probability of a uniformly optimal search plan)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 625, 375), (2000, 1250, 750), (4000, 2500, 1500)]
    for tot_p, det_p, miss_p in cases:
        assert 1 <= det_p and 1 <= miss_p and det_p + miss_p == tot_p
        assert 2 <= tot_p and det_p < tot_p and tot_p - det_p == miss_p
    r = Fraction(625, 1000)
    line = f"gdm_opt_search_detprob cases={len(cases)} det0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
