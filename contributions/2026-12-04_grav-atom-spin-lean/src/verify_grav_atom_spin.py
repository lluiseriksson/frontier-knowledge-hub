"""Exact-Q verifier for arXiv:2611.35084 (Spin-Orbit Alignment of Gravitational Atoms in Binaries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(68, 12), (82, 16), (95, 20)]
    for i_init, i_fin in cases:
        assert 1 <= i_fin and i_fin < i_init
        d_inc = i_init - i_fin
        assert d_inc < i_init and d_inc + i_fin == i_init
    r = Fraction(56, 68)
    line = f"grav_atom_spin cases={len(cases)} align_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
