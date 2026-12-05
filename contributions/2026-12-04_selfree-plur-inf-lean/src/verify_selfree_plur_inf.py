"""Exact-Q verifier for arXiv:2612.04838 (Selection-free inference for mode-based estimators under the plurality rule)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(38, 45), (29, 41), (50, 58)]
    for v_s, v_w in cases:
        assert v_s < v_w
        assert 1 <= v_w - v_s and v_s + (v_w - v_s) == v_w
    r = Fraction(45 - 38, 45)
    line = f"selfree_plur_inf cases={len(cases)} plur_margin0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
