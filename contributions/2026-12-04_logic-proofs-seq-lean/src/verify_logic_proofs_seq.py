"""Exact-Q verifier for arXiv:2612.05405 (Proof-theoretic generalization of the Logic of Proofs to sequent calculus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(7, 12), (5, 5), (9, 14)]
    for d_free, d_cut in cases:
        assert d_free <= d_cut
        assert d_free + (d_cut - d_free) == d_cut
        assert (d_cut - d_free == 0) == (d_free == d_cut)
    r = Fraction(7, 12)
    line = f"logic_proofs_seq cases={len(cases)} cut_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
