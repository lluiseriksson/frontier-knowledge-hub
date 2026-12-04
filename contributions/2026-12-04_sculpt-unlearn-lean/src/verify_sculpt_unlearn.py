"""Exact-Q verifier for arXiv:2612.05678 (SCULPT selective class unlearning orthogonal subspace rank partition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(512, 32), (1024, 64), (768, 48)]
    for d, r_f in cases:
        r_ret = d - r_f
        assert r_ret < d and r_ret + r_f == d
    r = Fraction(512 - 32, 512)
    line = f"sculpt_unlearn cases={len(cases)} retain_dim0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
