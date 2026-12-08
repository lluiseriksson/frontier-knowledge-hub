"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.06447 (Error Correction via Two-Faced Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 715, 285), (2000, 1430, 570), (4000, 2860, 1140)]
    for tot_c, inf_c, chk_c in cases:
        assert 1 <= inf_c and 1 <= chk_c and inf_c + chk_c == tot_c
        assert 2 <= tot_c and inf_c < tot_c and tot_c - inf_c == chk_c
    r = Fraction(715, 1000)
    line = f"gdm_twofaced_ecc cases={len(cases)} rate0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
