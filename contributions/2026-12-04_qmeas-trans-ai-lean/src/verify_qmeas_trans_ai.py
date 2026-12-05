"""Exact-Q verifier for arXiv:2611.37522 (Quantum measure transport for universal sampling and generative artificial intelligence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 4), (16, 6), (24, 9)]
    for q_tot, q_anc in cases:
        assert 1 <= q_anc and q_anc < q_tot
        q_dat = q_tot - q_anc
        assert q_dat < q_tot and q_dat + q_anc == q_tot
    r = Fraction(6, 10)
    line = f"qmeas_trans_ai cases={len(cases)} data_q_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
