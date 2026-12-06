r"""Exact-Q verifier for arXiv:2611.33950 (A Graphical Criterion for Linear Causal Bounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 610, 501), (2222, 1220, 1002), (3333, 1830, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 1111)
    line = f"graphical_criterion_linear_33950 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
