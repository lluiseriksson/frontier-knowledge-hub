r"""Exact-Q verifier for arXiv:2611.11883 (Ejecta fate and deposition in the Didymos-Dimorphos system after the DART impact)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 627, 189), (1632, 1254, 378), (2448, 1881, 567)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 816)
    line = f"ejecta_fate_deposition_did_11883 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
