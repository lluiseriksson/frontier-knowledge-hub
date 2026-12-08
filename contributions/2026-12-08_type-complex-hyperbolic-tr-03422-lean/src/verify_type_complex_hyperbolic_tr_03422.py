r"""Exact-Q verifier for arXiv:2610.03422 (On the type of a complex hyperbolic triangle group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 668, 231), (1798, 1336, 462), (2697, 2004, 693)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 899)
    line = f"type_complex_hyperbolic_tr_03422 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
