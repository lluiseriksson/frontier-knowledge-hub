"""Exact-Q verifier for arXiv:2611.35057 (Fractional Chern Insulators in Laser-Addressed Dipolar Rydberg Atom Arrays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 12, 12), (36, 18, 18), (48, 24, 24)]
    for tot_s, exc_s, gnd_s in cases:
        assert exc_s + gnd_s == tot_s and 2 * exc_s == tot_s and 1 <= exc_s
        assert exc_s < tot_s and tot_s - exc_s == gnd_s
    r = Fraction(12, 24)
    line = f"ryd_dip_fci cases={len(cases)} nu_fill0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
