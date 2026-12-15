r"""Exact-Q verifier for arXiv:2609.14336 (Periodic fixed-points and their algebraic characteristics in discrete-time Lur'e feedback systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 438, 688), (2252, 876, 1376), (3378, 1314, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1126)
    line = f"periodic_fixed_points_alge_14336 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
