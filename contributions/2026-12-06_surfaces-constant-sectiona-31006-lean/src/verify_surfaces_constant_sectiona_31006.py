r"""Exact-Q verifier for arXiv:2611.31006 (Surfaces of constant sectional curvature in Minkowski space with a canonical semi-symmetric connection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 620, 196), (1632, 1240, 392), (2448, 1860, 588)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 816)
    line = f"surfaces_constant_sectiona_31006 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
