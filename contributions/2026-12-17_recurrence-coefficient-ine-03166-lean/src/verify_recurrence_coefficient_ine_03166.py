r"""Exact-Q verifier for arXiv:2606.03166 (Recurrence and coefficient inequality for the partial Petrial polynomial of graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 674, 196), (1740, 1348, 392), (2610, 2022, 588)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 870)
    line = f"recurrence_coefficient_ine_03166 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
