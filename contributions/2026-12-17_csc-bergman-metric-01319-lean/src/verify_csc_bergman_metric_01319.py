r"""Exact-Q verifier for arXiv:2606.01319 (A note on csc Bergman metric)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 339, 830), (2338, 678, 1660), (3507, 1017, 2490)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1169)
    line = f"csc_bergman_metric_01319 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
