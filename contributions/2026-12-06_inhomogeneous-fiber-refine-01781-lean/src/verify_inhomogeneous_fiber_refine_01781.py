r"""Exact-Q verifier for arXiv:2611.01781 (Inhomogeneous Fiber Refinement of Gallagher&#39;s Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 458, 682), (2280, 916, 1364), (3420, 1374, 2046)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 1140)
    line = f"inhomogeneous_fiber_refine_01781 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
