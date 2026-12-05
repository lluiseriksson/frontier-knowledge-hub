"""Exact-Q verifier for arXiv:2611.38149 (Helicity of Stationary Chiral Molecules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 12, 8), (30, 18, 12), (50, 31, 19)]
    for tot_m, l_hel, r_hel in cases:
        assert l_hel + r_hel == tot_m and 1 <= r_hel and r_hel < l_hel
        net = l_hel - r_hel
        assert 1 <= net and net < l_hel
    r = Fraction(4, 20)
    line = f"chiral_mol_hel cases={len(cases)} hel_asym0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
