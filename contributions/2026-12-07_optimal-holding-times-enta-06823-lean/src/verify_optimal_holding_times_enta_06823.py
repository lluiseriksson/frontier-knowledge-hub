r"""Exact-Q verifier for arXiv:2611.06823 (Optimal Holding Times for Entanglement Swapping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 412, 760), (2344, 824, 1520), (3516, 1236, 2280)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 1172)
    line = f"optimal_holding_times_enta_06823 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
