"""Exact-Q verifier for arXiv:2612.04851 (MOTSR second-order temporal finite-difference telescoping sum identity)."""
import hashlib
from fractions import Fraction

def main():
    seqs = [[10, 14, 21, 30, 42], [5, 3, 7, 12, 8], [0, 4, 16, 36, 64]]
    for s in seqs:
        d1 = [s[i+1] - s[i] for i in range(len(s)-1)]
        d2 = [d1[i+1] - d1[i] for i in range(len(d1)-1)]
        assert sum(d2) == d1[-1] - d1[0]
    r = Fraction(seqs[0][-1] - seqs[0][0], len(seqs[0]) - 1)
    line = f"motsr_vid_det cases={len(seqs)} avg_vel={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
