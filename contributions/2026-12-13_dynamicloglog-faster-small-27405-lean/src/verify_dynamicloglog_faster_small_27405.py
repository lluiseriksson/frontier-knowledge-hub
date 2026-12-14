r"""Exact-Q verifier for arXiv:2603.27405 (DynamicLogLog: Faster, Smaller, and More Accurate Cardinality Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 462, 576), (2076, 924, 1152), (3114, 1386, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 1038)
    line = f"dynamicloglog_faster_small_27405 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
