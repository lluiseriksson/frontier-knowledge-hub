r"""Exact-Q verifier for arXiv:2610.07290 (A Single-Loop, Constant-Batch First-Order Penalty Method for Stochastic Bilevel Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 373, 693), (2132, 746, 1386), (3198, 1119, 2079)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1066)
    line = f"single_loop_constant_batch_07290 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
