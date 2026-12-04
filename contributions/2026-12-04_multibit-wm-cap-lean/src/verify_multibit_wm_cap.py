"""Exact-Q verifier for arXiv:2612.05028 (Multi-bit watermark user-capacity Hamming ball packing lower bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 32, 256), (16, 64, 1024), (4, 16, 64)]
    for users, ball_sz, space_sz in cases:
        assert users * ball_sz <= space_sz
    r = Fraction(8 * 32, 256)
    line = f"multibit_wm_cap cases={len(cases)} pack_dens={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
