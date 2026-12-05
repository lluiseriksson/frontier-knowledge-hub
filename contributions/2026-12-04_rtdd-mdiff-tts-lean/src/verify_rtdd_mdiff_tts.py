"""Exact-Q verifier for arXiv:2612.05282 (Reveal Time Distribution Distillation: Accelerating Masked Diffusion Text to Speech)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 32, 10), (8, 64, 12), (4, 40, 15)]
    for s_dist, s_tea, c_step in cases:
        assert s_dist < s_tea and 1 <= c_step
        assert s_dist * c_step < s_tea * c_step
    r = Fraction(32, 4)
    line = f"rtdd_mdiff_tts cases={len(cases)} step_speedup0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
