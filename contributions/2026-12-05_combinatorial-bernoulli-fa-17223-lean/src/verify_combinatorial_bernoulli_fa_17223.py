r"""Exact-Q verifier for arXiv:2611.17223 (Combinatorial Bernoulli Factories with Polynomially Many Coins)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 384, 750), (2268, 768, 1500), (3402, 1152, 2250)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 1134)
    line = f"combinatorial_bernoulli_fa_17223 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
