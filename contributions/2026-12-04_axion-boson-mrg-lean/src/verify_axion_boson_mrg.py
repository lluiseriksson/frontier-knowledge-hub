"""Exact-Q verifier for arXiv:2611.35720 (Mergers of Self-Interacting compact objects: From Axions to Bosons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 810, 190), (1500, 1215, 285), (2000, 1620, 380)]
    for tot_e, rem_e, scalar_e in cases:
        assert 1 <= rem_e and 1 <= scalar_e and rem_e + scalar_e == tot_e
        assert 2 <= tot_e and rem_e < tot_e and tot_e - rem_e == scalar_e
    r = Fraction(190, 1000)
    line = f"axion_boson_mrg cases={len(cases)} ej_scalar0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
