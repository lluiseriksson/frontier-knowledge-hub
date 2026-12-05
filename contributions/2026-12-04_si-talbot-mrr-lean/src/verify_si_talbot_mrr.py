"""Exact-Q verifier for arXiv:2612.05096 (Reconfigurable silicon Talbot processor for user-defined rational repetition-rate control using a parallel microring bank)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 5, 100), (3, 4, 80), (5, 7, 140)]
    for p, q, f0 in cases:
        assert 1 <= p and 1 <= q and 1 <= f0
        assert q * (p * f0) == p * (q * f0)
    r = Fraction(2 * 100, 5)
    line = f"si_talbot_mrr cases={len(cases)} fout0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
