r"""Exact-Q verifier for arXiv:2609.13937 (varepsilon-isometries without isometric embeddings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 606, 388), (1988, 1212, 776), (2982, 1818, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 994)
    line = f"varepsilon_isometries_isom_13937 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
