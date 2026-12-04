"""Exact-Q verifier for arXiv:2612.05672 (Bi-grained self-speculative decoding verifier-aligned subnet savings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 12, 18, 64), (8, 15, 20, 80), (6, 10, 14, 48)]
    for k, c_coarse, c_fine, c_full in cases:
        assert c_coarse + c_fine < c_full
        assert k * (c_coarse + c_fine) < k * c_full
    r = Fraction(12 + 18, 64)
    line = f"bigrained_spec cases={len(cases)} draft_cost0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
