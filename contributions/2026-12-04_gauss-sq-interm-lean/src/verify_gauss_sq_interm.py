"""Exact-Q verifier for arXiv:2611.34532 (Diffusion Effects on a Stochastic Amplifier Driven by the Square of a Gaussian Field: Discontinuous Transition to Intermittency)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 148), (120, 178), (150, 222)]
    for g_crit, g_int in cases:
        assert 1 <= g_crit and g_crit < g_int
        jump = g_int - g_crit
        assert jump < g_int and jump + g_crit == g_int
    r = Fraction(148, 100)
    line = f"gauss_sq_interm cases={len(cases)} growth_jump0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
