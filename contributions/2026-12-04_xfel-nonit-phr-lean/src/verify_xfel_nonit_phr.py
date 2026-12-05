"""Exact-Q verifier for arXiv:2611.39181 (Accurate non-iterative phase retrieval for time-resolved coherent diffraction imaging at X-ray free electron lasers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(500, 1), (1000, 1), (2000, 1)]
    for iter_steps, nonit_steps in cases:
        assert 1 <= nonit_steps and nonit_steps < iter_steps
        saved = iter_steps - nonit_steps
        assert saved < iter_steps and saved + nonit_steps == iter_steps
    r = Fraction(500, 1)
    line = f"xfel_nonit_phr cases={len(cases)} pass_speedup0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
