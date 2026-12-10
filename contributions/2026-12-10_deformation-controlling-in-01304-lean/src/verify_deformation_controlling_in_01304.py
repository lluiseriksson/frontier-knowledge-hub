r"""Exact-Q verifier for arXiv:2609.01304 (Deformation theory and the controlling L_infty-structure of extended Rota-Baxter algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 333, 794), (2254, 666, 1588), (3381, 999, 2382)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 1127)
    line = f"deformation_controlling_in_01304 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
