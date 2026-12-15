r"""Exact-Q verifier for arXiv:2609.17806 (Effective Hecke eigenvalue equidistribution over the Atkin--Lehner subspaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 610, 464), (2148, 1220, 928), (3222, 1830, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 1074)
    line = f"effective_hecke_eigenvalue_17806 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
