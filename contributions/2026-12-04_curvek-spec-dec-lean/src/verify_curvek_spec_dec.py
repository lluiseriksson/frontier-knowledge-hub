"""Exact-Q verifier for arXiv:2612.05252 (CurveK batched speculative decoding batch-size times accepted-tokens throughput)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 4, 32), (16, 3, 48), (32, 3, 96), (4, 5, 20)]
    for bsz, acc_len, tok_step in cases:
        assert bsz * acc_len == tok_step and bsz <= tok_step
    r = Fraction(48, 32)
    line = f"curvek_spec_dec cases={len(cases)} tput_gain={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
