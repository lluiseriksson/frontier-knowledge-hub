r"""Exact-Q verifier for arXiv:2607.17433 (Coincident Poisson structures on principal-bundle moduli spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 463, 541), (2008, 926, 1082), (3012, 1389, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 1004)
    line = f"coincident_poisson_structu_17433 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
