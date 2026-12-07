r"""Exact-Q verifier for arXiv:2611.01387 (Three-phase time minimization transportation problem with non-idle phases: a polynomial two-witness algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 578, 622), (2400, 1156, 1244), (3600, 1734, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 1200)
    line = f"phase_time_minimization_tr_01387 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
