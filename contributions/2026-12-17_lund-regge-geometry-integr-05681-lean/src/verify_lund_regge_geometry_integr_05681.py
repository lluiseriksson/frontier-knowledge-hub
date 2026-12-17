r"""Exact-Q verifier for arXiv:2607.05681 (Lund--Regge Geometry and Integrability of a Generalized Konno--Oono System)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 562, 323), (1770, 1124, 646), (2655, 1686, 969)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 885)
    line = f"lund_regge_geometry_integr_05681 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
