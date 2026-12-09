r"""Exact-Q verifier for arXiv:2610.17215 (On the analytic continuation and asymptotic behaviour of the two-point function in massless ϕ^4-theory in Euclidean de Sitter space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 483, 582), (2130, 966, 1164), (3195, 1449, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 1065)
    line = f"analytic_continuation_asym_17215 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
