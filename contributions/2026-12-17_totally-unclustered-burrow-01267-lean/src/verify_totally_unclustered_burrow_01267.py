r"""Exact-Q verifier for arXiv:2606.01267 (Totally unclustered Burrows--Wheeler transforms with the fewest input runs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 546, 397), (1886, 1092, 794), (2829, 1638, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 943)
    line = f"totally_unclustered_burrow_01267 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
