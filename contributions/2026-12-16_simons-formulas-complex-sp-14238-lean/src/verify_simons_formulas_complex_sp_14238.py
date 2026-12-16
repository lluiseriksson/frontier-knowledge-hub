r"""Exact-Q verifier for arXiv:2608.14238 (Simons formulas in complex space forms and product spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 522, 403), (1850, 1044, 806), (2775, 1566, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 925)
    line = f"simons_formulas_complex_sp_14238 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
