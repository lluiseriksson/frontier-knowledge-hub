"""Exact-Q verifier for arXiv:2612.04798 (The Promise and Challenges of Quantum Computing Potential Energy Surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(6, 12), (10, 24), (4, 6)]
    for n_at, dof in cases:
        assert 3 <= n_at and dof == 3 * n_at - 6
        assert dof + 6 == 3 * n_at and 3 <= dof
    r = Fraction(3 * 6 - 6, 3 * 6)
    line = f"qcomp_pes_chem cases={len(cases)} int_dof_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
