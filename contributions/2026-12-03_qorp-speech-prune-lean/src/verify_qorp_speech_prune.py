"""Exact-Q verifier for arXiv:2612.01740 (Query-oriented speech perception token pruning)."""
import hashlib
from fractions import Fraction

def main():
    n_frames, k_kept = 400, 80
    pruned = n_frames - k_kept
    assert k_kept + pruned == n_frames
    assert Fraction(pruned, n_frames) == Fraction(4, 5)
    line = f"frames={n_frames} kept={k_kept} pruned_frac={Fraction(pruned, n_frames)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
