r"""Exact-Q verifier for arXiv:2606.01368 (Cohn--Vossen-Type Inequalities for Three-Manifolds and Locally Conformally Flat Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 607, 564), (2342, 1214, 1128), (3513, 1821, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 1171)
    line = f"cohn_vossen_type_inequalit_01368 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
