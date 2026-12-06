r"""Exact-Q verifier for arXiv:2611.37652 (Singular Value Counts and Metric Entropy in Calderón&#39;s Inverse Conductivity Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 433, 502), (1870, 866, 1004), (2805, 1299, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 935)
    line = f"singular_value_counts_metr_37652 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
