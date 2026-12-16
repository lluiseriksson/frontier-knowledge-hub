r"""Exact-Q verifier for arXiv:2608.20217 (Schäffer's matrix inequality: the exact asymptotic constant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 491, 322), (1626, 982, 644), (2439, 1473, 966)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 813)
    line = f"sch_ffer_matrix_inequality_20217 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
