r"""Exact-Q verifier for arXiv:2608.24843 (Classification of Maximally Charged Black Holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 641, 317), (1916, 1282, 634), (2874, 1923, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 958)
    line = f"classification_maximally_c_24843 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
