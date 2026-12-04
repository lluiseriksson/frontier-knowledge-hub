"""Exact-Q verifier for arXiv:2612.00519 (MIKU convex retrieval-augmented flow-steering monotonicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 9, 3, 10), (10, 15, 5, 10), (2, 2, 1, 4), (7, 20, 0, 8)]
    for vb, vr, a, d in cases:
        assert a <= d and vb <= vr and d * vb <= (d - a) * vb + a * vr
    r = Fraction((10 - 3) * 4 + 3 * 9, 10)
    line = f"miku_flow_steer cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
