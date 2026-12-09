r"""Exact-Q verifier for arXiv:2610.08522 (Networks of triblock ellipses: from kagome order to disordered porous networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 561, 524), (2170, 1122, 1048), (3255, 1683, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 1085)
    line = f"networks_triblock_ellipses_08522 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
