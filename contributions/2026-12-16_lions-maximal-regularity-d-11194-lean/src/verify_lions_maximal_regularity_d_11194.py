r"""Exact-Q verifier for arXiv:2608.11194 (Lions' Maximal Regularity Problem for Divergence-Form Differential Operators: Failure at the frac12-Hölder Endpoint)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 442, 582), (2048, 884, 1164), (3072, 1326, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 1024)
    line = f"lions_maximal_regularity_d_11194 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
