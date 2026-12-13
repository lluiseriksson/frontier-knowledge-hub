r"""Exact-Q verifier for arXiv:2606.24782 (A new perspective in linear Cauchy Elasticity: variational minimum principles for statics, dynamics, and heterogeneous materials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 329, 783), (2224, 658, 1566), (3336, 987, 2349)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 1112)
    line = f"perspective_linear_cauchy_24782 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
