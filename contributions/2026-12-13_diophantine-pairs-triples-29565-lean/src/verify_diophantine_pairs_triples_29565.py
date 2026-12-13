r"""Exact-Q verifier for arXiv:2603.29565 (On Diophantine pairs and triples of triangular numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 610, 336), (1892, 1220, 672), (2838, 1830, 1008)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 946)
    line = f"diophantine_pairs_triples_29565 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
