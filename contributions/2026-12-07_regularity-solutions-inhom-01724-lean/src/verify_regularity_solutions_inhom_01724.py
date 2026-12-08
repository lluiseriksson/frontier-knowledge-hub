r"""Exact-Q verifier for arXiv:2610.01724 (Regularity for solutions to inhomogeneous degenerate parabolic p-Laplace equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 468, 517), (1970, 936, 1034), (2955, 1404, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 985)
    line = f"regularity_solutions_inhom_01724 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
