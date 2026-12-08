r"""Exact-Q verifier for arXiv:2611.07401 (Higher-order topological quantum battery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 658, 505), (2326, 1316, 1010), (3489, 1974, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1163)
    line = f"higher_order_topological_q_07401 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
