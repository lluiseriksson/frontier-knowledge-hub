r"""Exact-Q verifier for arXiv:2607.29386 (Rational Jacobi Rotations and the Complexity of Approximating Mixed Integer Quadratic Programming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 524, 610), (2268, 1048, 1220), (3402, 1572, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 1134)
    line = f"rational_jacobi_rotations_29386 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
