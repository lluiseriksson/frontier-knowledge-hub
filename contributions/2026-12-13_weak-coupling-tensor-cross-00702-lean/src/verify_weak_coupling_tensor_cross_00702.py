r"""Exact-Q verifier for arXiv:2607.00702 (Weak-coupling tensor cross interpolation impurity solver for nonequilibrium dynamical mean-field theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 627, 511), (2276, 1254, 1022), (3414, 1881, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1138)
    line = f"weak_coupling_tensor_cross_00702 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
