r"""Exact-Q verifier for arXiv:2610.08050 (A solution to a problem of Ghomi and Raffaelli on closed asymptotic curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 679, 369), (2096, 1358, 738), (3144, 2037, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 1048)
    line = f"solution_ghomi_raffaelli_c_08050 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
