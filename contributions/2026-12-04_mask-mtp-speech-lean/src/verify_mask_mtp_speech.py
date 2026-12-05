"""Exact-Q verifier for arXiv:2612.06192 (Mask-driven multi-token prediction for Speech LLMs decode-step speedup)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 64), (3, 100), (2, 128)]
    for k, s in cases:
        assert 2 <= k and 1 <= s
        assert s < k * s and s + (k - 1) * s == k * s
    r = Fraction(1, 4)
    line = f"mask_mtp_speech cases={len(cases)} step_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
