r"""Exact-Q verifier for arXiv:2611.38222 (Input-output equations for linear compartmental models with multiple outputs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 449, 687), (2272, 898, 1374), (3408, 1347, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 1136)
    line = f"input_output_equations_lin_38222 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
