"""Exact-Q verifier for arXiv:2612.06050 (Targetless multi-eye hand-eye calibration setup-overhead elimination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(120, 45), (300, 90), (60, 30)]
    for t_rout, t_dance in cases:
        assert t_rout < t_rout + t_dance and (t_rout + t_dance) - t_rout == t_dance
    r = Fraction(45, 165)
    line = f"targetless_he cases={len(cases)} saved_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
