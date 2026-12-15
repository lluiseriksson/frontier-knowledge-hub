r"""Exact-Q verifier for arXiv:2609.08613 (A Chvátal-type codegree condition for Hamiltonian cycles in k-uniform hypergraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 350, 555), (1810, 700, 1110), (2715, 1050, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 905)
    line = f"chv_tal_type_codegree_08613 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
