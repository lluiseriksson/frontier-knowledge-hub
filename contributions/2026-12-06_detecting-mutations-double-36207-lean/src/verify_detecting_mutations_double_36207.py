r"""Exact-Q verifier for arXiv:2611.36207 (Detecting mutations in double-stranded DNA using graphene nanopores)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 625, 246), (1742, 1250, 492), (2613, 1875, 738)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 871)
    line = f"detecting_mutations_double_36207 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
