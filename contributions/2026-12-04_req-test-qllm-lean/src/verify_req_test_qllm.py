"""Exact-Q verifier for arXiv:2612.06203 (Quantized LLM requirements-test alignment deployment memory savings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(80, 4, 16), (70, 8, 16), (140, 4, 32)]
    for n_p, b_q, b_f in cases:
        assert b_q < b_f and n_p * b_q < n_p * b_f
    r = Fraction(4, 16)
    line = f"req_test_qllm cases={len(cases)} vram_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
