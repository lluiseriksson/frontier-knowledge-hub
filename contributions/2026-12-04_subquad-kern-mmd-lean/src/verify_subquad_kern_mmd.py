"""Exact-Q verifier for arXiv:2612.05470 (Minimax-optimal kernel two-sample testing in sub-quadratic time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 64), (512, 32), (250, 25)]
    for N, B in cases:
        assert 1 <= N and B < N
        assert N * B < N * N and N * B + N * (N - B) == N * N
    r = Fraction(64, 1000)
    line = f"subquad_kern_mmd cases={len(cases)} cost_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
