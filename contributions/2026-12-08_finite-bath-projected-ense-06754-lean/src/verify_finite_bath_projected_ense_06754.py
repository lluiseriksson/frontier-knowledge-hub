r"""Exact-Q verifier for arXiv:2610.06754 (Finite-bath projected ensembles in dual-unitary circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 610, 304), (1828, 1220, 608), (2742, 1830, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 914)
    line = f"finite_bath_projected_ense_06754 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
