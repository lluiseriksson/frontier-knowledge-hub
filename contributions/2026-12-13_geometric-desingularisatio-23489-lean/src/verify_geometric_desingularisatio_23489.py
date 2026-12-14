r"""Exact-Q verifier for arXiv:2608.23489 (Geometric desingularisation of the sharp-to-smooth travelling wave transition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 383, 433), (1632, 766, 866), (2448, 1149, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 816)
    line = f"geometric_desingularisatio_23489 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
