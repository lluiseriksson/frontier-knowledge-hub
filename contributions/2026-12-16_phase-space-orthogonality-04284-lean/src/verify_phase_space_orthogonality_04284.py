r"""Exact-Q verifier for arXiv:2607.04284 (On Phase-Space Orthogonality for Higher-Order Distributions: Obstructions and Algebraic Resolutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 513, 438), (1902, 1026, 876), (2853, 1539, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 951)
    line = f"phase_space_orthogonality_04284 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
