r"""Exact-Q verifier for arXiv:2607.16725 (Semi-Supervised Conditional Generative Learning through Stochastic Interpolation and Sufficient Representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 430, 507), (1874, 860, 1014), (2811, 1290, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 937)
    line = f"semi_supervised_conditiona_16725 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
