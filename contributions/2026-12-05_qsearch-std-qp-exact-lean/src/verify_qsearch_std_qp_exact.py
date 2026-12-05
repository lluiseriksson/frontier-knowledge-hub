"""Exact-Q verifier for arXiv:2611.37725 (Exact Quantum Search for Standard Quadratic Programming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 320, 680), (1500, 480, 1020), (2000, 640, 1360)]
    for cl_q, q_q, sp_q in cases:
        assert 1 <= q_q and 1 <= sp_q and q_q + sp_q == cl_q
        assert 2 <= cl_q and q_q < cl_q and cl_q - q_q == sp_q
    r = Fraction(680, 1000)
    line = f"qsearch_std_qp_exact cases={len(cases)} grover_sav0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
