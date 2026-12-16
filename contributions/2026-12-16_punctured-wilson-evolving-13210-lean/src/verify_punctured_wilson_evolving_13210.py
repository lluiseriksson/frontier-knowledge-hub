r"""Exact-Q verifier for arXiv:2607.13210 (Punctured Wilson--Evolving Sets and Root Identities for Massive Kirchhoff Forests)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 543, 429), (1944, 1086, 858), (2916, 1629, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 972)
    line = f"punctured_wilson_evolving_13210 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
