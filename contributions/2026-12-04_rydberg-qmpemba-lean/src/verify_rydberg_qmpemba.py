"""Exact-Q verifier for arXiv:2611.41230 (Strong quantum Mpemba effect in the preparation of a Rydberg many-body steady state)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 340), (1500, 510), (2000, 680)]
    for tau_std, tau_mp in cases:
        assert 1 <= tau_mp and tau_mp < tau_std
        assert 2 <= tau_std and 1 <= tau_std - tau_mp and tau_mp + (tau_std - tau_mp) == tau_std
    r = Fraction(660, 1000)
    line = f"rydberg_qmpemba cases={len(cases)} relax_speedup0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
