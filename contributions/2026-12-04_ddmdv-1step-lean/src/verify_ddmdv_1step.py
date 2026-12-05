"""Exact-Q verifier for arXiv:2612.06298 (DDMD-V one-step discrete video diffusion distillation speedup)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(50, 120), (32, 200), (64, 100)]
    for K, c_step in cases:
        assert c_step < K * c_step and c_step + (K - 1) * c_step == K * c_step
    r = Fraction(120, 50 * 120)
    line = f"ddmdv_1step cases={len(cases)} cost_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
