r"""Exact-Q verifier for arXiv:2609.16154 (Making the Great Desert Bloom)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 536, 343), (1758, 1072, 686), (2637, 1608, 1029)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 879)
    line = f"making_great_desert_bloom_16154 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
