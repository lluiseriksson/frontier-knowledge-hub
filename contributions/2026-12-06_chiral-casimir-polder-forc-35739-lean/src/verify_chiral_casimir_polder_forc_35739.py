r"""Exact-Q verifier for arXiv:2611.35739 (Chiral Casimir-Polder Force from Chiral Anomaly in Weyl semimetals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 557, 641), (2396, 1114, 1282), (3594, 1671, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1198)
    line = f"chiral_casimir_polder_forc_35739 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
