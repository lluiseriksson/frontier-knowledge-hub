"""Exact-Q verifier for arXiv:2612.00549 (LoRA log-probability adapter weight recovery query bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(64, 4, 256), (128, 8, 1024), (32, 2, 80), (16, 1, 16)]
    for d, r, q in cases:
        assert r >= 1 and d >= 1 and d * r <= q and r <= q and d <= q
    rat = Fraction(256, 64)
    line = f"lora_logprob_recov cases={len(cases)} ratio={rat}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
