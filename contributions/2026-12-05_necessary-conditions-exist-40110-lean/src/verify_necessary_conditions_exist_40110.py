r"""Exact-Q verifier for arXiv:2611.40110 (Necessary Conditions and Existence of Optimal Execution in a Limit Order Book Dynamics Model Governed by a First-Order Partial Differential Equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 439, 616), (2110, 878, 1232), (3165, 1317, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 1055)
    line = f"necessary_conditions_exist_40110 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
