"""Exact-Q verifier for arXiv:2612.03623 (Web-to-Table RAG precision-coverage factorization)."""
import hashlib
from fractions import Fraction

def main():
    f_ok, f_err, n_tot = 63, 7, 100
    f_filled = f_ok + f_err
    prec = Fraction(f_ok, f_filled)
    cov = Fraction(f_filled, n_tot)
    recall = Fraction(f_ok, n_tot)
    assert prec * cov == recall
    assert recall <= prec and recall <= cov
    line = f"prec={prec} cov={cov} recall={recall} exact_prod=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
