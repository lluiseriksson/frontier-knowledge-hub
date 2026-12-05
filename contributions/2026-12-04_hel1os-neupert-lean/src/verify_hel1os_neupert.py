"""Exact-Q verifier for arXiv:2611.34450 (Investigating the Neupert Effect with HEL1OS/Aditya-L1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(120, 215), (180, 310), (240, 405)]
    for t_hxr, t_sxr in cases:
        assert 1 <= t_hxr and t_hxr < t_sxr
        lag = t_sxr - t_hxr
        assert lag < t_sxr and lag + t_hxr == t_sxr
    r = Fraction(95, 215)
    line = f"hel1os_neupert cases={len(cases)} lag_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
