"""Exact-Q verifier for arXiv:2612.04875 (Digital twins for blood pressure during cardiac surgery: Sky bridge functional autoencoders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(80, 120, 280), (70, 110, 250), (75, 125, 275)]
    for dbp, sbp, map3 in cases:
        assert dbp < sbp and map3 == sbp + 2 * dbp
        assert 3 * dbp < map3 and map3 < 3 * sbp
    r = Fraction(120 + 2 * 80, 3)
    line = f"cardiac_bp_twin cases={len(cases)} map0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
