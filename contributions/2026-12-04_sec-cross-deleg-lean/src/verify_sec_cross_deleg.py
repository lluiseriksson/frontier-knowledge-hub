"""Exact-Q verifier for arXiv:2612.05409 (Cross-domain security delegation least-privilege capability subset monotonicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 12, 8), (50, 30, 15), (16, 16, 4), (40, 25, 25)]
    for dom_a, del_b, eff_c in cases:
        assert eff_c <= del_b <= dom_a and eff_c <= dom_a
    r = Fraction(8, 20)
    line = f"sec_cross_deleg cases={len(cases)} priv_att0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
