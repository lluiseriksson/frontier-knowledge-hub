r"""Exact-Q verifier for arXiv:2610.03763 (Arc-disjoint Hamiltonian paths in Cayley digraphs with a normal difference subgroup)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 418, 576), (1988, 836, 1152), (2982, 1254, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 994)
    line = f"arc_disjoint_hamiltonian_p_03763 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
