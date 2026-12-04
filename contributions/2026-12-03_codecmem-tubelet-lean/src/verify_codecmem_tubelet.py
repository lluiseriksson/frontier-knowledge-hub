"""Exact-Q verifier for arXiv:2612.04174 (CodecMem motion-compensated tubelet visual memory)."""
import hashlib
from fractions import Fraction

def main():
    t_frames, b_tok, r_res = 64, 256, 32
    raw = t_frames * b_tok
    codec = b_tok + (t_frames - 1) * r_res
    saved = raw - codec
    assert saved == (t_frames - 1) * (b_tok - r_res)
    cr = Fraction(raw, codec)
    assert cr > 7
    line = f"raw={raw} codec={codec} saved={saved} compression={cr}x"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
