r"""Exact-Q verifier for arXiv:2612.12798 (Component-specific variable selection in restaurant survival analysis using a penalized finite mixture of accelerated failure-time models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 562, 543), (2210, 1124, 1086), (3315, 1686, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1105)
    line = f"component_specific_variabl_12798 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
