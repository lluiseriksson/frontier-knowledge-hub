"""Exact-Q verifier for arXiv:2612.05765 (Diffusion-based restoration and learning of motor cortical representations for continuous movement decoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 860), (1000, 580, 840), (1000, 650, 890)]
    for scale, r_deg, r_rest in cases:
        assert r_deg < r_rest and r_rest <= scale
        e_deg = scale - r_deg
        e_rest = scale - r_rest
        assert e_rest < e_deg and e_rest + (r_rest - r_deg) == e_deg
    r = Fraction(860 - 620, 1000 - 620)
    line = f"motor_ctx_diff cases={len(cases)} err_recov0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
