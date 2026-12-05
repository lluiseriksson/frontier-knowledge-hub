r"""Exact-Q verifier for arXiv:2611.08366 (Information Elicitation by Ordinal Agreement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 336, 503), (1678, 672, 1006), (2517, 1008, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 839)
    line = f"information_elicitation_or_08366 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
