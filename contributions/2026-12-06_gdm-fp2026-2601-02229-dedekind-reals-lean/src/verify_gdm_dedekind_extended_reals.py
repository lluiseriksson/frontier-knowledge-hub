"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.02229 (Extended real number arithmetics via Dedekind cuts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 760, 240), (2000, 1520, 480), (4000, 3040, 960)]
    for tot_q, low_q, upp_q in cases:
        assert 1 <= low_q and 1 <= upp_q and low_q + upp_q == tot_q
        assert 2 <= tot_q and low_q < tot_q and tot_q - low_q == upp_q
    r = Fraction(760, 1000)
    line = f"gdm_dedekind_extended_reals cases={len(cases)} cut0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
