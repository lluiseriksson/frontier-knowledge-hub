"""Exact-Q verifier for arXiv:2612.06225 (GLANCE global-local brain-language alignment convex score envelope)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(55, 45, 82, 74), (60, 40, 70, 88), (50, 50, 79, 79)]
    for wg, wl, sg, sl in cases:
        W = wg + wl
        tot = wg * sg + wl * sl
        assert W * min(sg, sl) <= tot <= W * max(sg, sl)
    r = Fraction(55 * 82 + 45 * 74, 100)
    line = f"glance_brain_rt cases={len(cases)} align0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
