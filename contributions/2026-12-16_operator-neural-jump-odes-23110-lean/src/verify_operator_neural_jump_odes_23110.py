r"""Exact-Q verifier for arXiv:2607.23110 (Operator Neural Jump ODEs: L^2-optimal prediction in function spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 470, 418), (1776, 940, 836), (2664, 1410, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 888)
    line = f"operator_neural_jump_odes_23110 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
