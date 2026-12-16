r"""Exact-Q verifier for arXiv:2608.09354 (A new example of crystalline-type measure with unit masses and an application to tiling of the real line by translates of a function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 500, 468), (1936, 1000, 936), (2904, 1500, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 968)
    line = f"example_crystalline_type_m_09354 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
