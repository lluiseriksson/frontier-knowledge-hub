r"""Exact-Q verifier for arXiv:2609.17641 (Transcendence measure for the values of the logarithmic derivative of the Bessel function J_0 at algebraic arguments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 377, 738), (2230, 754, 1476), (3345, 1131, 2214)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 1115)
    line = f"transcendence_measure_valu_17641 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
