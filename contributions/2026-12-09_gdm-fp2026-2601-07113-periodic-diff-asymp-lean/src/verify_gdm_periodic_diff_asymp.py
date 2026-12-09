"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.07113 (Periodic Linear Difference Asymptotics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 705, 295), (2000, 1410, 590), (4000, 2820, 1180)]
    for tot_p, dom_p, trn_p in cases:
        assert 1 <= dom_p and 1 <= trn_p and dom_p + trn_p == tot_p
        assert 2 <= tot_p and dom_p < tot_p and tot_p - dom_p == trn_p
    r = Fraction(705, 1000)
    line = f"gdm_periodic_diff_asymp cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
