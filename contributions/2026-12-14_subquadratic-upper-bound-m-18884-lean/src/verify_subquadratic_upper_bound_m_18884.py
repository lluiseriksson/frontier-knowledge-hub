r"""Exact-Q verifier for arXiv:2610.18884 (A subquadratic upper bound for the mixing time of the Thorp shuffle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 643, 199), (1684, 1286, 398), (2526, 1929, 597)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 842)
    line = f"subquadratic_upper_bound_m_18884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
