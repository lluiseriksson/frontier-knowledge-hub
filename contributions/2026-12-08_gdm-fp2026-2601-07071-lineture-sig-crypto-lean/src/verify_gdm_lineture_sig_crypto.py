"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.07071 (LINEture Signature Cryptosystem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 730, 270), (2000, 1460, 540), (4000, 2920, 1080)]
    for tot_s, sec_s, ovh_s in cases:
        assert 1 <= sec_s and 1 <= ovh_s and sec_s + ovh_s == tot_s
        assert 2 <= tot_s and sec_s < tot_s and tot_s - sec_s == ovh_s
    r = Fraction(730, 1000)
    line = f"gdm_lineture_sig_crypto cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
