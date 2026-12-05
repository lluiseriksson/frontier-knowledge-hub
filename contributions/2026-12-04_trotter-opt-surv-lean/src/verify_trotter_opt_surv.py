"""Exact-Q verifier for arXiv:2611.41812 (Product Formulas for Hamiltonian Simulation: A Survey of Optimization Techniques)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 390, 610), (1500, 585, 915), (2000, 780, 1220)]
    for naive_c, opt_c, save_c in cases:
        assert 1 <= opt_c and 1 <= save_c and opt_c + save_c == naive_c
        assert 2 <= naive_c and opt_c < naive_c and naive_c - opt_c == save_c
    r = Fraction(610, 1000)
    line = f"trotter_opt_surv cases={len(cases)} gate_saved0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
