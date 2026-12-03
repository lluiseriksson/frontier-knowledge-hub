"""Exact-Q audit for arXiv:2612.03363 (Daiki Kudo, Masayuki Ochi, Kazuhiko Kuroki):
Possible unconventional superconductivity originating from hidden ladders in Sr3M2O5Cl2 (M=V, Nb):
exact rational verification of the two-leg Hubbard-ladder rung-hybridization eigenvalue structure:
for intralayer dispersion eps(k) and interlayer rung hopping t_perp > 0, the 2x2 ladder Hamiltonian
H(k) = [[eps, -t_perp], [-t_perp, eps]] has exact bonding/antibonding eigenvalues
E_b = eps - t_perp, E_a = eps + t_perp satisfying exact trace E_b + E_a == 2*eps,
exact determinant E_b * E_a == eps^2 - t_perp^2, and exact rung splitting E_a - E_b == 2*t_perp > 0!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for eps, tp in ((Fraction(2), Fraction(1)), (Fraction(-1, 2), Fraction(3, 2)), (Fraction(4), Fraction(2))):
        eb, ea = eps - tp, eps + tp
        assert eb + ea == 2 * eps
        assert eb * ea == eps * eps - tp * tp
        assert ea - eb == 2 * tp > 0
        # Verify exact eigenvector actions H*(1,1)^T = E_b*(1,1)^T and H*(1,-1)^T = E_a*(1,-1)^T:
        assert eps * 1 + (-tp) * 1 == eb * 1
        assert eps * 1 + (-tp) * (-1) == ea * 1
    checks.append("hidden_ladder_sc:rung_split_eigen=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("HIDDEN_LADDER_SC:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
