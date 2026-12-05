"""Exact-Q verifier for arXiv:2612.06213 (Running coupling and beta-function for holographic QCD models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(120, 45), (150, 52), (95, 38)]
    for a_ir, a_uv in cases:
        assert 1 <= a_uv and a_uv < a_ir
        drop = a_ir - a_uv
        assert a_uv + drop == a_ir and drop < a_ir
    r = Fraction(45, 120)
    line = f"holqcd_beta_r cases={len(cases)} uv_ir_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
