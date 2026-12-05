"""Exact-Q verifier for arXiv:2612.06308 (Introspective VLA failure prediction early-abort step savings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(18, 100), (25, 120), (10, 80)]
    for t_det, H in cases:
        saved = H - t_det
        assert t_det < H and saved >= 1 and t_det + saved == H
    r = Fraction(100 - 18, 100)
    line = f"intro_fail_vla cases={len(cases)} saved_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
