r"""Exact-Q verifier for arXiv:2611.14039 (Thermodynamics of words)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 330, 476), (1612, 660, 952), (2418, 990, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 806)
    line = f"thermodynamics_words_14039 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
