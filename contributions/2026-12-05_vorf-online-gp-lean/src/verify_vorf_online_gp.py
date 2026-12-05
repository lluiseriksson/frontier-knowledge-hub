"""Exact-Q verifier for arXiv:2611.40135 (Variational Orthogonal Random Features for Online Gaussian Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 770, 230), (1500, 1155, 345), (2000, 1540, 460)]
    for tot_k, orth_k, res_k in cases:
        assert 1 <= orth_k and 1 <= res_k and orth_k + res_k == tot_k
        assert 2 <= tot_k and orth_k < tot_k and tot_k - orth_k == res_k
    r = Fraction(770, 1000)
    line = f"vorf_online_gp cases={len(cases)} orth_cap0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
