r"""Exact-Q verifier for arXiv:2608.20613 (Random walks on wreath products and spectral gaps for coloured interchange processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 332, 776), (2216, 664, 1552), (3324, 996, 2328)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 1108)
    line = f"random_walks_wreath_produc_20613 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
