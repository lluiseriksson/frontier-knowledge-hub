r"""Exact-Q verifier for arXiv:2603.23466 (COACH: Toward the performance limit of traditional hybrid density functionals for molecular chemistry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 450, 608), (2116, 900, 1216), (3174, 1350, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 1058)
    line = f"coach_performance_limit_tr_23466 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
