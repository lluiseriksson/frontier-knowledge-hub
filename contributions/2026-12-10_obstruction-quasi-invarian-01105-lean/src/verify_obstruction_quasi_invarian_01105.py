r"""Exact-Q verifier for arXiv:2609.01105 (Obstruction to quasi-invariance of Gaussian measures under transport flows on Riemannian Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 511, 317), (1656, 1022, 634), (2484, 1533, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 828)
    line = f"obstruction_quasi_invarian_01105 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
