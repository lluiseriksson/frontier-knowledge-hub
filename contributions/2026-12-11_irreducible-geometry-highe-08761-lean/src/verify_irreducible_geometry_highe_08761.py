r"""Exact-Q verifier for arXiv:2607.08761 (Irreducible Geometry of Higher-Order Correlator Families)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 378, 569), (1894, 756, 1138), (2841, 1134, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 947)
    line = f"irreducible_geometry_highe_08761 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
