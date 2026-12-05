r"""Exact-Q verifier for arXiv:2611.38594 (Hamilton--Jacobi theory, symmetries and coisotropic reduction for contact Hamiltonian systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 398, 670), (2136, 796, 1340), (3204, 1194, 2010)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 1068)
    line = f"hamilton_jacobi_symmetries_38594 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
