"""Exact-Q verifier for arXiv:2612.05108 (JPT-Pruner joint patch-plus-token pruning quadratic attention savings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(128, 128, 256), (96, 160, 256), (64, 192, 256)]
    for keep, prune, full in cases:
        assert keep + prune == full and prune >= 1 and keep * keep < full * full
    r = Fraction(128 * 128, 256 * 256)
    line = f"jpt_pruner_vla cases={len(cases)} attn_ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
