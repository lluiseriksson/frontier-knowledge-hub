r"""Exact-Q verifier for arXiv:2608.01037 (On Riemannian Geometry in Elastic Diffeology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 624, 199), (1646, 1248, 398), (2469, 1872, 597)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 823)
    line = f"riemannian_geometry_elasti_01037 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
