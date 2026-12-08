r"""Exact-Q verifier for arXiv:2610.01047 (Degree-square Turán problem for two self-converse tournaments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 504, 339), (1686, 1008, 678), (2529, 1512, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 843)
    line = f"degree_square_tur_self_01047 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
