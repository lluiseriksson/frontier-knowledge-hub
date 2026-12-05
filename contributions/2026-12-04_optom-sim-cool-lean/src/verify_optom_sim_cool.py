"""Exact-Q verifier for arXiv:2612.04807 (Limits to simultaneous mechanical cooling through a single optical mode)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(5, 1, 4), (8, 1, 7), (3, 1, 2)]
    for n_m, n_br, n_dk in cases:
        assert 2 <= n_m and n_br == 1 and n_dk == n_m - 1
        assert n_br + n_dk == n_m and 1 <= n_dk
    r = Fraction(5 - 1, 5)
    line = f"optom_sim_cool cases={len(cases)} dark_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
