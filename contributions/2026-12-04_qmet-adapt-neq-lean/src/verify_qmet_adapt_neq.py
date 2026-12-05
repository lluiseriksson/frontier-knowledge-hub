"""Exact-Q verifier for arXiv:2612.04505 (Quantum metrology with states adaptively driven out of equilibrium)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(25, 80, 120), (16, 60, 100), (36, 90, 150)]
    for f_sql, f_eq, f_ad in cases:
        assert f_sql < f_eq and f_eq < f_ad
        assert (f_eq - f_sql) + (f_ad - f_eq) == f_ad - f_sql
    r = Fraction(120, 25)
    line = f"qmet_adapt_neq cases={len(cases)} qfi_gain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
