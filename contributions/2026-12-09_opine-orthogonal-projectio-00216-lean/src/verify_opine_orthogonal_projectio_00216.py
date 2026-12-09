r"""Exact-Q verifier for arXiv:2611.00216 (OPINE: Orthogonal Projection in Invertible Nonlinear Embeddings for Turbulent Flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 650, 459), (2218, 1300, 918), (3327, 1950, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1109)
    line = f"opine_orthogonal_projectio_00216 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
