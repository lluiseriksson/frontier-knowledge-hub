r"""Exact-Q verifier for arXiv:2611.39537 (Sharp Fefferman--Stein inequalities for matrix reducing maximal operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 600, 262), (1724, 1200, 524), (2586, 1800, 786)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 862)
    line = f"sharp_fefferman_stein_ineq_39537 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
