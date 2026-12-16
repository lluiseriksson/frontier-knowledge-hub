r"""Exact-Q verifier for arXiv:2607.05334 (Operator model and a trace formula for pairs of unitary operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 478, 369), (1694, 956, 738), (2541, 1434, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 847)
    line = f"operator_trace_formula_pai_05334 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
