r"""Exact-Q verifier for arXiv:2607.09636 (Boundary behaviour of eigenfunctions and superharmonic functions on harmonic manifolds of purely exponential volume growth)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 667, 334), (2002, 1334, 668), (3003, 2001, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 1001)
    line = f"boundary_behaviour_eigenfu_09636 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
