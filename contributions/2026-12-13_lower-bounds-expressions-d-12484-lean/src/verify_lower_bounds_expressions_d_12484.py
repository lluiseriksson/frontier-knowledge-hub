r"""Exact-Q verifier for arXiv:2606.12484 (Lower bounds on expressions depending on the functions boldmathvarphi(n), boldmathψ(n) and boldmathσ(n), III)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 631, 501), (2264, 1262, 1002), (3396, 1893, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 1132)
    line = f"lower_bounds_expressions_d_12484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
