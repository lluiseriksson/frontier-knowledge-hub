"""Exact-Q verifier for arXiv:2612.06244 (Control barrier-value function discrete-time forward safety invariance)."""
import hashlib
from fractions import Fraction

def main():
    # Discrete-time CBF condition: h(x_{k+1}) >= h(x_k) - alpha * h(x_k) = (1 - alpha) * h(x_k) >= 0!
    # Scaled in basis points (S = 100): if 0 <= a <= S and 0 <= h0 and S*h1 >= (S - a)*h0 then h1 >= 0!
    cases = [(100, 20, 50, 42), (100, 30, 80, 60), (100, 10, 40, 36)]
    for S, a, h0, h1 in cases:
        assert 0 <= a <= S and 0 <= h0 and S * h1 >= (S - a) * h0 and h1 >= 0
    r = Fraction(42, 50)
    line = f"cbvf_safety_tr cases={len(cases)} retain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
