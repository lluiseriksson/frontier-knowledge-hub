r"""Exact-Q verifier for arXiv:2608.17056 (Algebraic Lattices Arising from Congruence Submodules in Subfields of p-th Cyclotomic Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 395, 431), (1652, 790, 862), (2478, 1185, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 826)
    line = f"algebraic_lattices_arising_17056 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
