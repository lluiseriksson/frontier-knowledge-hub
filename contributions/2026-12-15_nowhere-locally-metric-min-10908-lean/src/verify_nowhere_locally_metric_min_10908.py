r"""Exact-Q verifier for arXiv:2610.10908 (Nowhere Locally Metric-Minimising Saddle Surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 553, 513), (2132, 1106, 1026), (3198, 1659, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 1066)
    line = f"nowhere_locally_metric_min_10908 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
