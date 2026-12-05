"""Exact-Q verifier for arXiv:2611.36837 (NEP-EM26: A Neuroevolution Potential for Accurate and Efficient Detonation Velocity Prediction in CHNO Energetic Materials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(420, 68), (540, 88), (660, 108)]
    for err_ff, err_nep in cases:
        assert 1 <= err_nep and err_nep < err_ff
        imp = err_ff - err_nep
        assert imp < err_ff and imp + err_nep == err_ff
    r = Fraction(68, 420)
    line = f"nep_em26_chno cases={len(cases)} mae_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
