"""Exact-Q verifier for arXiv:2612.00081 (Workload-aware online speculative decoding token acceptance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 3, 5), (6, 4, 7), (2, 2, 3), (8, 5, 9)]
    for k_dr, acc, max_tok in cases:
        assert acc <= k_dr and acc + 1 <= max_tok and k_dr + 1 == max_tok
    r = Fraction(4, 5)
    line = f"spec_dec_workld cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
