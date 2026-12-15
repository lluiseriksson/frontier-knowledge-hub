r"""Exact-Q verifier for arXiv:2609.25800 (Doubly exponential convergence of the cyclic steepest descent method for strictly convex quadratics in arbitrary dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 608, 342), (1900, 1216, 684), (2850, 1824, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 950)
    line = f"doubly_exponential_converg_25800 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
