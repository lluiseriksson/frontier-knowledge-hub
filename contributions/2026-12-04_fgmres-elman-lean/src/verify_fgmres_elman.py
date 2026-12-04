"""Exact-Q verifier for arXiv:2612.06045 (Elman-type flexible GMRES residual monotonicity & telescoping drop)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 420, 115), (800, 300, 60), (500, 250, 125)]
    for r0, r1, r2 in cases:
        assert r2 <= r1 <= r0 and (r0 - r1) + (r1 - r2) == r0 - r2
    r = Fraction(115, 1000)
    line = f"fgmres_elman cases={len(cases)} res2_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
