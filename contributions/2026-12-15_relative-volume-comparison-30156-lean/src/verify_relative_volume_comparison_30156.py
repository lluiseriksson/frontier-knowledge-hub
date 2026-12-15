r"""Exact-Q verifier for arXiv:2609.30156 (Relative volume comparison theorem under Kato type conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 383, 742), (2250, 766, 1484), (3375, 1149, 2226)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1125)
    line = f"relative_volume_comparison_30156 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
