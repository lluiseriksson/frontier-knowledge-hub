"""Exact-Q verifier for arXiv:2612.01295 (Recall Before Glimpse mobile-cloud bandwidth savings)."""
import hashlib
from fractions import Fraction

def main():
    q_tot, h_hits, frames, kb_frame = 200, 140, 16, 128
    raw_kb = q_tot * frames * kb_frame
    mem_kb = (q_tot - h_hits) * frames * kb_frame
    saved_kb = h_hits * frames * kb_frame
    assert mem_kb + saved_kb == raw_kb
    assert Fraction(saved_kb, raw_kb) == Fraction(7, 10)
    line = f"raw_KB={raw_kb} mem_KB={mem_kb} saved_frac={Fraction(saved_kb, raw_kb)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
