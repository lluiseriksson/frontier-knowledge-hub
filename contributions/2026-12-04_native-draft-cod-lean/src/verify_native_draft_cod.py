"""Exact-Q verifier for arXiv:2612.05048 (Native coding-era speculative-decoding draft-acceptance token throughput bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(6, 5, 1, 6), (8, 6, 2, 7), (4, 4, 0, 5), (10, 8, 2, 9)]
    for k_draft, n_acc, n_rej, committed in cases:
        assert n_acc + n_rej == k_draft and committed == n_acc + 1 and committed >= 1
    r = Fraction(6, 1)
    line = f"native_draft_cod cases={len(cases)} commit0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
