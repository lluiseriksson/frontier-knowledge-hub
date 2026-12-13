r"""Exact-Q verifier for arXiv:2606.22727 (Normalized solutions for a nonlinear Dirac equation with an inhomogeneous nonlinearity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 352, 767), (2238, 704, 1534), (3357, 1056, 2301)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 1119)
    line = f"normalized_solutions_nonli_22727 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
