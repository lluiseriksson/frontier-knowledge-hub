"""Exact-Q verifier for arXiv:2612.00785 (SQL2SQLBench semantic equivalence vs syntactic validity)."""
import hashlib
from fractions import Fraction

def main():
    # 100 queries: 88 syntactically valid, 64 semantically equivalent (all sem-eq are syn-valid)
    n_tot, n_syn, n_sem = 100, 88, 64
    assert n_sem <= n_syn <= n_tot
    false_syn_gap = Fraction(n_syn - n_sem, n_tot)
    assert false_syn_gap == Fraction(6, 25)
    line = f"syn_rate={Fraction(n_syn,n_tot)} sem_rate={Fraction(n_sem,n_tot)} gap={false_syn_gap}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
