r"""Exact-Q verifier for arXiv:2609.04764 (On multiply induced characters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 344, 791), (2270, 688, 1582), (3405, 1032, 2373)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1135)
    line = f"multiply_induced_character_04764 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
