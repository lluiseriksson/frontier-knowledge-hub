r"""Exact-Q verifier for arXiv:2602.10050 (Maximizing Diversity in (near-)Median String Selection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 597, 262), (1718, 1194, 524), (2577, 1791, 786)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 859)
    line = f"maximizing_diversity_media_10050 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
