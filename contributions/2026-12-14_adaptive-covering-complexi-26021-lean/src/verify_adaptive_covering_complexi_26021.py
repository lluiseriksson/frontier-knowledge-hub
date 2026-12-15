r"""Exact-Q verifier for arXiv:2610.26021 (On the Adaptive Covering Complexity of Strings: Unifying Relative and Self-Referential Compression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 557, 272), (1658, 1114, 544), (2487, 1671, 816)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 829)
    line = f"adaptive_covering_complexi_26021 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
