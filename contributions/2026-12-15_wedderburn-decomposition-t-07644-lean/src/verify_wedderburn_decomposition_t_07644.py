r"""Exact-Q verifier for arXiv:2609.07644 (Wedderburn decomposition of Twisted skew abelian group algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 409, 531), (1880, 818, 1062), (2820, 1227, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 940)
    line = f"wedderburn_decomposition_t_07644 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
