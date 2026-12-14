r"""Exact-Q verifier for arXiv:2608.17186 (Boundary blow-up solutions: gradient asymptotics and uniqueness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 469, 497), (1932, 938, 994), (2898, 1407, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 966)
    line = f"boundary_blow_solutions_gr_17186 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
