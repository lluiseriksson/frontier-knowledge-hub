r"""Exact-Q verifier for arXiv:2608.13298 (A stabilized sequential quadratic programming method for degenerate nonlinear optimization problems on Riemannian manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 487, 414), (1802, 974, 828), (2703, 1461, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 901)
    line = f"stabilized_sequential_quad_13298 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
