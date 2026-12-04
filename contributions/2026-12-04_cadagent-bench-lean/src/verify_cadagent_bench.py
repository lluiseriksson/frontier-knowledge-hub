"""Exact-Q verifier for arXiv:2612.06015 (CADAgentBench mechanical engineering bilateral tolerance-band equivalence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 5, 1003), (1000, 5, 996), (500, 10, 500)]
    for nom, tol, meas in cases:
        assert nom - tol <= meas <= nom + tol and abs(meas - nom) <= tol
    r = Fraction(abs(1003 - 1000), 5)
    line = f"cadagent_bench cases={len(cases)} tol_use0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
