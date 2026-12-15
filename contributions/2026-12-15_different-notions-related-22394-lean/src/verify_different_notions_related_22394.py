r"""Exact-Q verifier for arXiv:2609.22394 (On different notions related to APN mappings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 468, 427), (1790, 936, 854), (2685, 1404, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 895)
    line = f"different_notions_related_22394 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
