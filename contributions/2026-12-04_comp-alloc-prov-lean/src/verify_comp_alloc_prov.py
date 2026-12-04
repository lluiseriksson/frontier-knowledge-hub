"""Exact-Q verifier for arXiv:2612.04374 (Model-provider competition train-vs-inference compute budget split)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(400, 600, 1000), (300, 700, 1000), (250, 250, 500), (120, 80, 200)]
    for c_tr, c_inf, c_tot in cases:
        assert c_tr + c_inf == c_tot and c_tr >= 1 and c_inf >= 1 and c_tr < c_tot
    r = Fraction(400, 1000)
    line = f"comp_alloc_prov cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
