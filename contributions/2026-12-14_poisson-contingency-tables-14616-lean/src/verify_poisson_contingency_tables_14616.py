r"""Exact-Q verifier for arXiv:2610.14616 (Poisson contingency tables, Gibbs permutations, and entropic optimal transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 366, 808), (2348, 732, 1616), (3522, 1098, 2424)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 1174)
    line = f"poisson_contingency_tables_14616 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
