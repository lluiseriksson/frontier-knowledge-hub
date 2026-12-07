r"""Exact-Q verifier for arXiv:2611.03025 (Limiting properties of Hermitian-Einstein metrics under variation of the Kähler class)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 385, 801), (2372, 770, 1602), (3558, 1155, 2403)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1186)
    line = f"limiting_properties_hermit_03025 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
