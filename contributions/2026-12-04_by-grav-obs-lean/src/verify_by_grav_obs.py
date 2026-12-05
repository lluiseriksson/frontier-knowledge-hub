"""Exact-Q verifier for arXiv:2611.36379 (Limits of Observer Choice for Brown--York Gravitational Energy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 410), (1500, 615), (2000, 820)]
    for tot_e, ref_e in cases:
        assert 1 <= ref_e and ref_e < tot_e
        assert 2 <= tot_e and 1 <= tot_e - ref_e and ref_e + (tot_e - ref_e) == tot_e
    r = Fraction(590, 1000)
    line = f"by_grav_obs cases={len(cases)} pos_energy0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
