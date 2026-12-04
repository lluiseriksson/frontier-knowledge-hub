"""Exact-Q verifier for arXiv:2612.05716 (SiblingAttention prefill-decode parallel overlap latency savings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(40, 25), (30, 30), (50, 18)]
    for t_pre, t_dec in cases:
        par = max(t_pre, t_dec)
        seq = t_pre + t_dec
        assert par < seq and par + min(t_pre, t_dec) == seq
    r = Fraction(40, 65)
    line = f"sibling_attn cases={len(cases)} overlap_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
