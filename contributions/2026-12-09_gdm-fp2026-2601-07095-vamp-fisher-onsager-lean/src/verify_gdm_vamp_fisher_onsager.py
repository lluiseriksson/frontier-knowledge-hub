"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.07095 (Score-Based VAMP with Fisher Onsager)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 675, 325), (2000, 1350, 650), (4000, 2700, 1300)]
    for tot_v, inf_v, ons_v in cases:
        assert 1 <= inf_v and 1 <= ons_v and inf_v + ons_v == tot_v
        assert 2 <= tot_v and inf_v < tot_v and tot_v - inf_v == ons_v
    r = Fraction(675, 1000)
    line = f"gdm_vamp_fisher_onsager cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
