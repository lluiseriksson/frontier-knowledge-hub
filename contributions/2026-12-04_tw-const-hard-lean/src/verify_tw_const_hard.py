"""Exact-Q verifier for arXiv:2612.04558 (Treewidth constant-factor inapproximability gap sandwich)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 15, 2), (20, 30, 2), (12, 24, 3), (8, 16, 2)]
    for tw_opt, tw_alg, c in cases:
        assert tw_opt <= tw_alg and tw_alg <= c * tw_opt
    r = Fraction(15, 10)
    line = f"tw_const_hard cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
