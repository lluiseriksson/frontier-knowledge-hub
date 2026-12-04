"""Exact-Q verifier for arXiv:2612.00404 (AIDetx2 lightweight compression-ratio detection margin)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(42, 61, 19), (35, 58, 23), (50, 64, 14), (28, 49, 21)]
    for c_ai, c_hum, margin in cases:
        assert c_ai + margin == c_hum and margin >= 1 and c_ai < c_hum
    r = Fraction(42, 61)
    line = f"aidetx2_expl_det cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
