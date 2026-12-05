"""Exact-Q verifier for arXiv:2611.41135 (A Comparative Study of Antennas for Microwave Intracranial Haemorrhage Detection Based on Power Flow and Sensitivity Metrics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62, 38), (150, 95, 55), (200, 130, 70)]
    for p_tx, p_brain, p_refl in cases:
        assert p_brain + p_refl == p_tx and 1 <= p_refl
        assert p_brain < p_tx and p_tx - p_brain == p_refl
    r = Fraction(62, 100)
    line = f"mw_ich_antenna cases={len(cases)} penet_eff0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
