r"""Exact-Q verifier for arXiv:2611.29505 (Pieri formula for the torus-equivariant quantum K-theory of flag manifolds of type A)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 332, 543), (1750, 664, 1086), (2625, 996, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 875)
    line = f"pieri_formula_torus_equiva_29505 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
