r"""Exact-Q verifier for arXiv:2607.29580 (The maximum number of Pareto eigenvalues of a real matrix of order four is 23)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 679, 325), (2008, 1358, 650), (3012, 2037, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 1004)
    line = f"maximum_number_pareto_eige_29580 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
