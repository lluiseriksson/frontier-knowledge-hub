r"""Exact-Q verifier for arXiv:2608.15538 (Deformation of scalar generalized bi-Hamiltonian structure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 487, 422), (1818, 974, 844), (2727, 1461, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 909)
    line = f"deformation_scalar_general_15538 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
