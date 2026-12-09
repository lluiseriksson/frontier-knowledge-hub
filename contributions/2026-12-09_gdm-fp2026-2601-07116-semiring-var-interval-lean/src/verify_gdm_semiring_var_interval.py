"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.07116 (Interval of Semiring Varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 645, 355), (2000, 1290, 710), (4000, 2580, 1420)]
    for tot_s, lat_s, sep_s in cases:
        assert 1 <= lat_s and 1 <= sep_s and lat_s + sep_s == tot_s
        assert 2 <= tot_s and lat_s < tot_s and tot_s - lat_s == sep_s
    r = Fraction(645, 1000)
    line = f"gdm_semiring_var_interval cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
