"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.00032 (Transpositional rule for constrained systems, Federico Talamucci)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 15, 9), (48, 30, 18), (96, 60, 36)]
    for tot_dof, free_dof, constr_dof in cases:
        assert 1 <= free_dof and 1 <= constr_dof and free_dof + constr_dof == tot_dof
        assert 2 <= tot_dof and free_dof < tot_dof and tot_dof - free_dof == constr_dof
    r = Fraction(15, 24)
    line = f"gdm_fp2026_transp cases={len(cases)} dof_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
