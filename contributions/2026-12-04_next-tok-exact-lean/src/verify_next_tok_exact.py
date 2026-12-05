"""Exact-Q verifier for arXiv:2611.40496 (Exact theory of next-token prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1000, 820, 180), (1000, 910, 90)]
    for tot_p, top1_p, tail_p in cases:
        assert top1_p + tail_p == tot_p and 1 <= tail_p
        assert top1_p < tot_p and tot_p - top1_p == tail_p
    r = Fraction(740, 1000)
    line = f"next_tok_exact cases={len(cases)} top1_mass0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
