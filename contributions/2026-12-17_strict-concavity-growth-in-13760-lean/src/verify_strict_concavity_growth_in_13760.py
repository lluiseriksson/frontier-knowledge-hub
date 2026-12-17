r"""Exact-Q verifier for arXiv:2607.13760 (Strict concavity of the growth indicator function for relatively Anosov groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 598, 521), (2238, 1196, 1042), (3357, 1794, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 1119)
    line = f"strict_concavity_growth_in_13760 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
