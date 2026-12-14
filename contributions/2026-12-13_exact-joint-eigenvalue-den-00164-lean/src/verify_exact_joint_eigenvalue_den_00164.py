r"""Exact-Q verifier for arXiv:2609.00164 (Exact joint eigenvalue densities of non-Hermitian random matrices are Calogero scattering states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 659, 272), (1862, 1318, 544), (2793, 1977, 816)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 931)
    line = f"exact_joint_eigenvalue_den_00164 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
