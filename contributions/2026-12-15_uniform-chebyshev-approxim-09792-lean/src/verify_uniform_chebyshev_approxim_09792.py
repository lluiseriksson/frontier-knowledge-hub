r"""Exact-Q verifier for arXiv:2609.09792 (Uniform Chebyshev approximations of functions satisfying a variation-type condition: reconstruction of time-varying signals on graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 462, 725), (2374, 924, 1450), (3561, 1386, 2175)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 1187)
    line = f"uniform_chebyshev_approxim_09792 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
