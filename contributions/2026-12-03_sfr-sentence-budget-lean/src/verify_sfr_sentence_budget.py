"""Exact-Q verifier for arXiv:2612.02064 (Selective sentence vs full-chain feedback retrieval)."""
import hashlib
from fractions import Fraction

def main():
    q, s, c = 20, 35, 280
    saved_tok = c - s
    quad_saved = (q + c) ** 2 - (q + s) ** 2
    assert quad_saved == (c - s) * (2 * q + c + s)
    speedup = Fraction((q + c) ** 2, (q + s) ** 2)
    assert speedup > 29
    line = f"saved_tok={saved_tok} quad_saved={quad_saved} attn_speedup={speedup}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
