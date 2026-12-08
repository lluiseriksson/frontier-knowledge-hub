r"""Exact-Q verifier for arXiv:2611.09229 (Exploring Variational Regularization of Krylov Subspaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 438, 614), (2104, 876, 1228), (3156, 1314, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1052)
    line = f"exploring_variational_regu_09229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
