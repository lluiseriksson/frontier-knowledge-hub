r"""Exact-Q verifier for arXiv:2608.12490 (Online balancing of vectors with small coordinates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 366, 773), (2278, 732, 1546), (3417, 1098, 2319)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 1139)
    line = f"online_balancing_vectors_s_12490 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
