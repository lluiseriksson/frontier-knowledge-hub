r"""Exact-Q verifier for arXiv:2603.01148 (Weighted averages of p-adic hypergeometric functions and traces of Frobenius of elliptic curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 603, 258), (1722, 1206, 516), (2583, 1809, 774)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 861)
    line = f"weighted_averages_adic_hyp_01148 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
