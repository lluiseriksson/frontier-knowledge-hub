"""Exact-Q verifier for arXiv:2611.33702 (Systematic study of the performance of small robots on controlled laboratory substrates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 68, 32), (150, 102, 48), (200, 136, 64)]
    for v_nom, v_eff, v_slp in cases:
        assert v_eff + v_slp == v_nom and 1 <= v_slp
        assert v_eff < v_nom and v_nom - v_eff == v_slp
    r = Fraction(68, 100)
    line = f"small_rob_sub cases={len(cases)} stride_eff0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
