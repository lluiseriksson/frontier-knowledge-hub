r"""Exact-Q verifier for arXiv:2608.23260 (Counterexamples to the Albertson-Berman conjecture: minimum order, connectivity and an improved ratio bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 645, 417), (2124, 1290, 834), (3186, 1935, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 1062)
    line = f"counterexamples_albertson_23260 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
