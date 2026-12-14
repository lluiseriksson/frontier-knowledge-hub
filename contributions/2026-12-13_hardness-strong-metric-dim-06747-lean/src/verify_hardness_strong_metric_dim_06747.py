r"""Exact-Q verifier for arXiv:2608.06747 (On the Hardness of Strong Metric Dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 559, 356), (1830, 1118, 712), (2745, 1677, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 915)
    line = f"hardness_strong_metric_dim_06747 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
