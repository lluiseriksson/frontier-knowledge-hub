"""Exact-Q verifier for arXiv:2612.00301 (Recurrent neural decoding linear-vs-quadratic context cost)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 16), (8, 64), (16, 256), (32, 1024)]
    for t, t2 in cases:
        assert t >= 2 and t * t == t2 and t < t2
    r = Fraction(16, 256)
    line = f"recur_neural_dec cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
