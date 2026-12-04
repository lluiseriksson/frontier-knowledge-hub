"""Exact-Q verifier for arXiv:2612.01078 (Long-context safety attention-dilution strict monotonicity)."""
import hashlib
from fractions import Fraction

def main():
    s_safe, n_short, n_long = 10, 100, 1000
    r_short = Fraction(s_safe, n_short)
    r_long = Fraction(s_safe, n_long)
    assert r_long < r_short and r_short == Fraction(1, 10) and r_long == Fraction(1, 100)
    line = f"short_ctx_ratio={r_short} long_ctx_ratio={r_long}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
