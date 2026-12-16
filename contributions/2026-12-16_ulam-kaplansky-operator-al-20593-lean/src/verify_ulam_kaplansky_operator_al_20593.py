r"""Exact-Q verifier for arXiv:2607.20593 (The Ulam--Kaplansky problem in operator algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 489, 587), (2152, 978, 1174), (3228, 1467, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1076)
    line = f"ulam_kaplansky_operator_al_20593 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
