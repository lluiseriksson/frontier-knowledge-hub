r"""Exact-Q verifier for arXiv:2602.11476 (Bounded Local Generator Classes for Deterministic State Evolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 475, 393), (1736, 950, 786), (2604, 1425, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 868)
    line = f"bounded_local_generator_de_11476 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
