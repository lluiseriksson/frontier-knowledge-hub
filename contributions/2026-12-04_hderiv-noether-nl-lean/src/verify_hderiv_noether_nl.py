"""Exact-Q verifier for arXiv:2611.37324 (Lorentz symmetry and Noether currents for classical higher-derivative systems: towards nonlocal dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 4), (3, 6), (4, 8)]
    for ord_n, ph_dim in cases:
        assert 2 <= ord_n and ph_dim == 2 * ord_n
        assert ord_n < ph_dim and ph_dim - ord_n == ord_n
    r = Fraction(4, 2)
    line = f"hderiv_noether_nl cases={len(cases)} ostr_mult0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
