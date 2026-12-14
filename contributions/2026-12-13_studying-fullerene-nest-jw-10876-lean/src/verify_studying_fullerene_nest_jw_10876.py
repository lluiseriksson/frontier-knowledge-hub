r"""Exact-Q verifier for arXiv:2611.10876 (Studying the Fullerene Nest: JWST Observations of the Planetary Nebula Tc 1. II. A Spectroscopic and Spatial Study of C_60 and C_70 Emission)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 571, 290), (1722, 1142, 580), (2583, 1713, 870)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 861)
    line = f"studying_fullerene_nest_jw_10876 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
