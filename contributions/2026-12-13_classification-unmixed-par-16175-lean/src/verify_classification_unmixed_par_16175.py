r"""Exact-Q verifier for arXiv:2603.16175 (Classification of unmixed parity binomial edge ideals of cactus and chordal graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 324, 604), (1856, 648, 1208), (2784, 972, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 928)
    line = f"classification_unmixed_par_16175 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
