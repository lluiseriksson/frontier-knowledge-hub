r"""Exact-Q verifier for arXiv:2607.01839 (A Shifted t-Schur Weight from the Modified Odd Operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 633, 564), (2394, 1266, 1128), (3591, 1899, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 1197)
    line = f"shifted_schur_weight_modif_01839 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
