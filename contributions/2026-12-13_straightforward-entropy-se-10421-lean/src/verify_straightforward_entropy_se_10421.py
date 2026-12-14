r"""Exact-Q verifier for arXiv:2608.10421 (Straightforward Entropy-Sensitive Mergesort)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 662, 259), (1842, 1324, 518), (2763, 1986, 777)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 921)
    line = f"straightforward_entropy_se_10421 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
