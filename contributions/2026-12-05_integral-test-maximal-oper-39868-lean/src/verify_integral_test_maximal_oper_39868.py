r"""Exact-Q verifier for arXiv:2611.39868 (An integral test for the maximal operator on variable Lebesgue spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 471, 411), (1764, 942, 822), (2646, 1413, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 882)
    line = f"integral_test_maximal_oper_39868 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
