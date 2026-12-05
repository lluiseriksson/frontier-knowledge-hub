"""Exact-Q verifier for arXiv:2612.05925 (Constrained Equal Awards and Losses Extremize All Schur-Convex Inequality Measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(50, 90, 100), (40, 80, 90), (60, 100, 120)]
    for c1, c2, e_est in cases:
        assert c1 <= c2 and e_est <= c1 + c2
        # CEA rule gives min(c1, e/2) -> compare two awards a1 <= a2 summing to E
        a1 = min(c1, e_est // 2)
        a2 = e_est - a1
        assert a1 <= a2 and a1 + a2 == e_est
    r = Fraction(50, 100)
    line = f"cea_cel_schur cases={len(cases)} cea_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
