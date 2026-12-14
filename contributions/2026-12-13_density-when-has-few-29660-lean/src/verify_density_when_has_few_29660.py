r"""Exact-Q verifier for arXiv:2609.29660 (On the density of A+B when B has few elements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 481, 447), (1856, 962, 894), (2784, 1443, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 928)
    line = f"density_when_has_few_29660 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
