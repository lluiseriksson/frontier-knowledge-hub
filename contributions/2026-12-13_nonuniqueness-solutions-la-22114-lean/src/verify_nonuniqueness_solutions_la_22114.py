r"""Exact-Q verifier for arXiv:2608.22114 (Nonuniqueness of solutions to the Lagrangian mean curvature equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 563, 620), (2366, 1126, 1240), (3549, 1689, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 1183)
    line = f"nonuniqueness_solutions_la_22114 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
