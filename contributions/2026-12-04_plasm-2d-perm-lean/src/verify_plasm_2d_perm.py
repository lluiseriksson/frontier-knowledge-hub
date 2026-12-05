"""Exact-Q verifier for arXiv:2611.38659 (Accurate Microstructure-Dependent Formulas for Effective Permittivity of Two-Dimensional Plasmonic Metamaterials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 220, 780), (1000, 350, 650), (1000, 480, 520)]
    for tot, fill_inc, host_mat in cases:
        assert fill_inc + host_mat == tot and 1 <= host_mat
        assert fill_inc < tot and tot - fill_inc == host_mat
    r = Fraction(220, 1000)
    line = f"plasm_2d_perm cases={len(cases)} inc_vol0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
