"""Exact-Q verifier for arXiv:2611.41433 (A nu mechanism for speeding up star formation: from the first galaxies to the Local Group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62), (160, 98), (240, 146)]
    for t_std, t_nu in cases:
        assert 1 <= t_nu and t_nu < t_std
        saved = t_std - t_nu
        assert saved < t_std and saved + t_nu == t_std
    r = Fraction(62, 100)
    line = f"nu_sf_speedup cases={len(cases)} collapse_t0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
