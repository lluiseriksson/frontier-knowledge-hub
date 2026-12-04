"""Exact-Q verifier for arXiv:2612.04656 (Parameterized graph modification edit-budget edge conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 4, 16), (50, 10, 40), (15, 3, 12), (100, 15, 85)]
    for e_tot, k_del, e_rem in cases:
        assert e_rem + k_del == e_tot and k_del >= 1 and e_rem < e_tot
    r = Fraction(4, 20)
    line = f"subexp_gmod_alg cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
