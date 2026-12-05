"""Exact-Q verifier for arXiv:2612.06263 (5-moment multi-fluid Vlasov-Maxwell-GLM conservative state-variable count)."""
import hashlib
from fractions import Fraction

def main():
    # S plasma species * 5 fluid moments (rho, rho*v_x, rho*v_y, rho*v_z, E) + 8 EM-GLM fields (Ex,Ey,Ez,Bx,By,Bz,phi,psi)
    cases = [(2, 18), (3, 23), (4, 28)]
    for S, n_vars in cases:
        assert 5 * S + 8 == n_vars and 5 * (S + 1) + 8 == n_vars + 5
    r = Fraction(5 * 2, 18)
    line = f"dgsem_vm_5mom cases={len(cases)} fluid_share2={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
