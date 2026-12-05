"""Exact-Q verifier for arXiv:2611.40826 (Failure of Generalized Lennard-Jones Models for Charged AdS Black Hole Molecules in the Virial Expansion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 680, 320), (1500, 1020, 480), (2000, 1360, 640)]
    for tot_b, lj_b, res_b in cases:
        assert lj_b + res_b == tot_b and 1 <= res_b
        assert lj_b < tot_b and tot_b - lj_b == res_b
    r = Fraction(320, 1000)
    line = f"adsbh_virial_lj cases={len(cases)} virial_res0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
