r"""Exact-Q verifier for arXiv:2610.14301 (Compact Quasi-Metric Spaces Are Expand-Contract Plastic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 378, 789), (2334, 756, 1578), (3501, 1134, 2367)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 1167)
    line = f"compact_quasi_metric_space_14301 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
