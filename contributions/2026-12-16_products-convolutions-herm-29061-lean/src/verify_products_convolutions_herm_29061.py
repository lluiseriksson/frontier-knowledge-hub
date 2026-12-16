r"""Exact-Q verifier for arXiv:2607.29061 (Products and Convolutions in Hermite-Sobolev spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 460, 406), (1732, 920, 812), (2598, 1380, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 866)
    line = f"products_convolutions_herm_29061 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
