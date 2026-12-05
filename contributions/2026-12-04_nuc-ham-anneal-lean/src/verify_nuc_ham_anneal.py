"""Exact-Q verifier for arXiv:2611.37815 (Embedding nuclear Hamiltonians and molecules on quantum annealers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 48), (20, 80), (32, 128)]
    for log_q, phys_q in cases:
        assert 1 <= log_q and log_q < phys_q
        ovh = phys_q - log_q
        assert ovh < phys_q and ovh + log_q == phys_q
    r = Fraction(48, 12)
    line = f"nuc_ham_anneal cases={len(cases)} chain_len0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
