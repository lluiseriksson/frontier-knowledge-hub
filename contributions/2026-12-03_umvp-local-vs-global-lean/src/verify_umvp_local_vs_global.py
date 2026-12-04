"""Exact-Q verifier for arXiv:2612.04098 (U-MVP local per-view vs global cross-view attention)."""
import hashlib
from fractions import Fraction

def main():
    v, n = 8, 256
    local_ops = v * n * n
    global_ops = (v * n) ** 2
    assert global_ops == v * local_ops
    assert Fraction(global_ops, local_ops) == Fraction(v, 1)
    line = f"V={v} N={n} local={local_ops} global={global_ops} factor={v}x"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
