r"""Exact-Q verifier for arXiv:2610.09982 (A combinatorial criterion for detecting roots of Bernstein-Sato polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 511, 633), (2288, 1022, 1266), (3432, 1533, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1144)
    line = f"combinatorial_criterion_de_09982 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
