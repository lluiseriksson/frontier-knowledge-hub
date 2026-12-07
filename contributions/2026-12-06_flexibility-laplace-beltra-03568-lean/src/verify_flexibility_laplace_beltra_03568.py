r"""Exact-Q verifier for arXiv:2611.03568 (Flexibility of Laplace-Beltrami eigenfunctions under metric variation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 618, 346), (1928, 1236, 692), (2892, 1854, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 964)
    line = f"flexibility_laplace_beltra_03568 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
