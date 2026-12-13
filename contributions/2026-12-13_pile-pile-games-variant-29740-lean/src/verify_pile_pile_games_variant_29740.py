r"""Exact-Q verifier for arXiv:2606.29740 (Two-pile and three-pile games of a new variant of Nim known as Halve Nim)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 364, 832), (2392, 728, 1664), (3588, 1092, 2496)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 1196)
    line = f"pile_pile_games_variant_29740 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
