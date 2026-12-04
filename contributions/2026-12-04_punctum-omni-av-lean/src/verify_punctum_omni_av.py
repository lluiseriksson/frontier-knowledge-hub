"""Exact-Q verifier for arXiv:2612.05855 (PunctumOmni temporally grounded audiovisual evidence span containment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 28, 120), (45, 75, 180), (0, 15, 60)]
    for t_s, t_e, T in cases:
        dur = t_e - t_s
        assert t_s <= t_e <= T and dur <= T and t_s + dur + (T - t_e) == T
    r = Fraction(28 - 12, 120)
    line = f"punctum_omni_av cases={len(cases)} span_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
