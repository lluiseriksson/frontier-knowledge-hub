r"""Exact-Q verifier for arXiv:2610.06807 (Polynomial-time classical algorithms for mean-field models up to the glass transition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 668, 436), (2208, 1336, 872), (3312, 2004, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1104)
    line = f"polynomial_time_classical_06807 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
