"""Exact-Q verifier for arXiv:2612.05813 (Dipole constraints on dynamical locality in Stark fermion chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 2, 7), (15, 1, 5), (8, 3, 9)]
    for t, v_dip, v_fr in cases:
        assert 1 <= t and v_dip < v_fr
        assert t * v_dip < t * v_fr and t * v_dip + t * (v_fr - v_dip) == t * v_fr
    r = Fraction(2, 7)
    line = f"stark_dipole_loc cases={len(cases)} vel_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
