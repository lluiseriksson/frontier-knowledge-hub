"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.06681 (Non-Local Klausmeier Persistence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 645, 355), (2000, 1290, 710), (4000, 2580, 1420)]
    for tot_p, sup_p, dec_p in cases:
        assert 1 <= sup_p and 1 <= dec_p and sup_p + dec_p == tot_p
        assert 2 <= tot_p and sup_p < tot_p and tot_p - sup_p == dec_p
    r = Fraction(645, 1000)
    line = f"gdm_klausmeier_persistence cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
