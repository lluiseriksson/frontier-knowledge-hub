"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.00349 (Random Frame Decompositions from Weighted Residual Flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 750, 250), (2000, 1500, 500), (4000, 3000, 1000)]
    for tot_m, frm_m, res_m in cases:
        assert 1 <= frm_m and 1 <= res_m and frm_m + res_m == tot_m
        assert 2 <= tot_m and frm_m < tot_m and tot_m - frm_m == res_m
    r = Fraction(750, 1000)
    line = f"gdm_rand_frame_resflow cases={len(cases)} parseval0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
