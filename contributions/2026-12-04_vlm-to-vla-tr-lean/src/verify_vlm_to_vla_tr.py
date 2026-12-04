"""Exact-Q verifier for arXiv:2612.05699 (VLM-to-VLA capability transfer convex combination envelope)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(60, 40, 84, 72), (70, 30, 90, 65), (50, 50, 78, 82)]
    for wp, wg, sp, sg in cases:
        tot = wp * sp + wg * sg
        W = wp + wg
        assert W * min(sp, sg) <= tot <= W * max(sp, sg)
    r = Fraction(60 * 84 + 40 * 72, 100)
    line = f"vlm_to_vla_tr cases={len(cases)} vla0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
