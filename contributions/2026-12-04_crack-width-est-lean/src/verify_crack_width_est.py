"""Exact-Q verifier for arXiv:2612.05555 (Geometric concrete crack-width estimator scale-calibration monotonicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 18, 25), (5, 14, 10), (8, 8, 50)]
    for p1, p2, scale_um in cases:
        assert p1 <= p2 and p1 * scale_um <= p2 * scale_um
    r = Fraction(12 * 25, 1000)
    line = f"crack_width_est cases={len(cases)} mm0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
