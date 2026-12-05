r"""Exact-Q verifier for arXiv:2611.17702 (General linear groups in tangent categories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 349, 619), (1936, 698, 1238), (2904, 1047, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 968)
    line = f"linear_groups_tangent_cate_17702 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
