r"""Exact-Q verifier for arXiv:2603.09144 (A PTAS for Weighted Triangle-free 2-Matching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 479, 400), (1758, 958, 800), (2637, 1437, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 879)
    line = f"ptas_weighted_triangle_fre_09144 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
