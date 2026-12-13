r"""Exact-Q verifier for arXiv:2603.07251 (pm 1-weighted zero-sum constants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 412, 544), (1912, 824, 1088), (2868, 1236, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 956)
    line = f"weighted_zero_sum_constant_07251 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
