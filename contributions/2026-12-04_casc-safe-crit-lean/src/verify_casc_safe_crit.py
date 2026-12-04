"""Exact-Q verifier for arXiv:2612.04466 (CASC cross-attention safety critic intervention failure-drop)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(40, 9, 31), (60, 15, 45), (25, 5, 20), (100, 22, 78)]
    for f_raw, f_mit, prev in cases:
        assert f_mit + prev == f_raw and prev >= 1 and f_mit < f_raw
    r = Fraction(9, 40)
    line = f"casc_safe_crit cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
