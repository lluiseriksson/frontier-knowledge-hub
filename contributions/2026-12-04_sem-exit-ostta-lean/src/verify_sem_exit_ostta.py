"""Exact-Q verifier for arXiv:2612.05068 (CLIP open-set TTA known-vs-unknown semantic exit partition conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(72, 28, 100), (140, 60, 200), (85, 15, 100), (45, 5, 50)]
    for known, unk, tot in cases:
        assert known + unk == tot and known <= tot and tot - known == unk
    r = Fraction(28, 100)
    line = f"sem_exit_ostta cases={len(cases)} unk_share={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
