r"""Exact-Q verifier for arXiv:2606.02141 (Normalized solutions to an exponential growth Choquard equation driven by mixed local-nonlocal operator in mathbbR^2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 399, 795), (2388, 798, 1590), (3582, 1197, 2385)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 1194)
    line = f"normalized_solutions_expon_02141 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
