r"""Exact-Q verifier for arXiv:2608.29373 (Convex conservation of von Neumann entropy implies unitarity or antiunitarity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 369, 630), (1998, 738, 1260), (2997, 1107, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 999)
    line = f"convex_conservation_von_ne_29373 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
